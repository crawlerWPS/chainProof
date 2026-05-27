from datetime import timedelta
from sqlmodel import select
from app.models.document import Document
from app.models.enterprise import Enterprise
from app.models.extracted_field import ExtractedField


def check_receivables(session, application, fields):
    results = []
    sellers = {f.seller_name for f in fields if f.seller_name}
    buyers = {f.buyer_name for f in fields if f.buyer_name}
    goods = {f.goods_name for f in fields if f.goods_name}
    amounts = [f.total_amount or f.amount for f in fields if f.total_amount or f.amount]
    invoice_nos = [f.invoice_no for f in fields if f.invoice_no]
    has_logistics = any(f.document_type in {"logistics", "acceptance"} for f in fields)
    dates = {
        "order": [f.order_date for f in fields if f.order_date],
        "contract": [f.sign_date for f in fields if f.sign_date],
        "invoice": [f.invoice_date for f in fields if f.invoice_date],
        "logistics": [f.delivery_date for f in fields if f.delivery_date],
        "acceptance": [f.acceptance_date for f in fields if f.acceptance_date],
    }
    sequence = [min(dates[key]) for key in ["order", "contract", "invoice", "logistics", "acceptance"] if dates[key]]
    date_issue = any(left > right for left, right in zip(sequence, sequence[1:]))
    over_due = any(f.payment_due_date and f.invoice_date and f.payment_due_date - f.invoice_date > timedelta(days=180) for f in fields)
    verified_amount = max(amounts) if amounts else 0
    applicant = session.get(Enterprise, application.applicant_enterprise_id)
    core = session.get(Enterprise, application.core_enterprise_id)
    payer_names = {f.payer_name for f in fields if f.payer_name}
    payee_names = {f.payee_name for f in fields if f.payee_name}
    payer_allowed = {name for name in [core.name if core else None, *buyers] if name}
    payer_mismatch = bool(payer_names and payer_allowed and not payer_names.issubset(payer_allowed))
    payee_mismatch = bool(payee_names and applicant and not payee_names.issubset({applicant.name}))
    duplicate_invoice = False
    for invoice_no in set(invoice_nos):
        rows = session.exec(
            select(Document.application_id)
            .join(ExtractedField, Document.id == ExtractedField.document_id)
            .where(ExtractedField.invoice_no == invoice_no)
        ).all()
        if len(set(rows)) > 1:
            duplicate_invoice = True
            break

    results.extend([
        {
            "rule_code": "R-AR-001",
            "rule_name": "交易主体一致性",
            "rule_category": "receivable",
            "result": "warning" if len(sellers) > 1 or len(buyers) > 1 else "pass",
            "severity": "high" if len(sellers) > 1 or len(buyers) > 1 else "low",
            "description": "合同、发票、订单主体存在不一致。" if len(sellers) > 1 or len(buyers) > 1 else "交易主体一致。",
            "suggestion": "核对买卖双方名称和统一社会信用代码。",
        },
        {
            "rule_code": "R-AR-002",
            "rule_name": "金额一致性",
            "rule_category": "receivable",
            "result": "warning" if amounts and (max(amounts) - min(amounts)) / max(amounts) > 0.05 else "pass",
            "severity": "medium",
            "description": "材料金额差异超过 5%。" if amounts and (max(amounts) - min(amounts)) / max(amounts) > 0.05 else "材料金额基本一致。",
            "suggestion": "复核合同、发票和订单金额。",
        },
        {
            "rule_code": "R-AR-003",
            "rule_name": "日期顺序合理性",
            "rule_category": "receivable",
            "result": "fail" if date_issue else "pass",
            "severity": "high" if date_issue else "low",
            "description": "存在订单、合同、发票、物流、验收日期倒挂。" if date_issue else "关键日期顺序合理。",
            "suggestion": "核对材料签署和开票时间。",
        },
        {
            "rule_code": "R-AR-004",
            "rule_name": "重复发票",
            "rule_category": "receivable",
            "result": "fail" if duplicate_invoice else "pass",
            "severity": "critical" if duplicate_invoice else "low",
            "description": "同一发票号已出现在多个融资申请中。" if duplicate_invoice else "未发现跨申请重复发票号。",
            "suggestion": "排查是否重复融资。",
        },
        {
            "rule_code": "R-AR-005",
            "rule_name": "账期异常",
            "rule_category": "receivable",
            "result": "warning" if over_due else "pass",
            "severity": "medium" if over_due else "low",
            "description": "账期超过 180 天。" if over_due else "账期处于正常范围。",
            "suggestion": "确认付款安排和核心企业付款能力。",
        },
        {
            "rule_code": "R-AR-006",
            "rule_name": "货品一致性",
            "rule_category": "receivable",
            "result": "warning" if len(goods) > 1 else "pass",
            "severity": "medium" if len(goods) > 1 else "low",
            "description": "合同、订单、发票或物流材料中的货品名称不一致。" if len(goods) > 1 else "货品名称基本一致。",
            "suggestion": "核对货品名称、规格型号和交易背景。" if len(goods) > 1 else "无需处理。",
        },
        {
            "rule_code": "R-AR-007",
            "rule_name": "付款主体异常",
            "rule_category": "receivable",
            "result": "fail" if payer_mismatch else "pass",
            "severity": "high" if payer_mismatch else "low",
            "description": "付款方与核心企业或买方不一致。" if payer_mismatch else "付款主体与核心企业或买方匹配。",
            "suggestion": "补充核心企业付款确认或三方确认文件。" if payer_mismatch else "无需处理。",
        },
        {
            "rule_code": "R-AR-008",
            "rule_name": "收款主体异常",
            "rule_category": "receivable",
            "result": "fail" if payee_mismatch else "pass",
            "severity": "high" if payee_mismatch else "low",
            "description": "收款方与申请企业不一致。" if payee_mismatch else "收款主体与申请企业匹配。",
            "suggestion": "核对回款账户和债权转让安排。" if payee_mismatch else "无需处理。",
        },
        {
            "rule_code": "R-AR-009",
            "rule_name": "物流缺失",
            "rule_category": "receivable",
            "result": "warning" if not has_logistics else "pass",
            "severity": "medium" if not has_logistics else "low",
            "description": "存在合同或发票但缺少物流/验收佐证。" if not has_logistics else "物流或验收材料已提供。",
            "suggestion": "补充物流单据或验收单。",
        },
        {
            "rule_code": "R-AR-010",
            "rule_name": "融资金额超额",
            "rule_category": "receivable",
            "result": "warning" if verified_amount and application.amount > verified_amount * 0.8 else "pass",
            "severity": "medium",
            "description": "融资金额超过可核验应收账款金额的 80%。" if verified_amount and application.amount > verified_amount * 0.8 else "融资金额未超过预警阈值。",
            "suggestion": "调整融资金额或补充更高金额佐证材料。",
        },
    ])
    return results
