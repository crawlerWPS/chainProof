from datetime import date
from app.models.enterprise import Enterprise


REQUIRED_BY_TYPE = {
    "factoring": {"contract", "invoice", "order", "logistics", "acceptance", "payment_confirmation"},
    "receivable_pledge": {"contract", "invoice", "payment_confirmation", "bank_statement"},
    "order_financing": {"order", "contract", "logistics", "payment_confirmation"},
    "inventory_financing": {"contract", "invoice", "logistics"},
}

MATERIAL_RULE_BY_TYPE = {
    "factoring": "R-MAT-001",
    "receivable_pledge": "R-MAT-002",
    "order_financing": "R-MAT-003",
    "inventory_financing": "R-MAT-001",
}


def check_materials(session, application, documents, fields):
    results = []
    existing = {d.document_type for d in documents}
    required = REQUIRED_BY_TYPE.get(application.financing_type, set())
    missing = sorted(required - existing)
    applicant = session.get(Enterprise, application.applicant_enterprise_id)
    applicant_names = {applicant.name} if applicant else set()
    applicant_codes = {applicant.credit_code} if applicant else set()
    names = {name for f in fields for name in [f.seller_name, f.payee_name] if name}
    credit_codes = {code for f in fields for code in [f.seller_credit_code] if code}
    name_mismatch = bool(applicant_names and names and not names.issubset(applicant_names))
    code_mismatch = bool(applicant_codes and credit_codes and not credit_codes.issubset(applicant_codes))
    expired_docs = [f.document_type for f in fields if f.payment_due_date and f.payment_due_date < date.today()]
    results.append({
        "rule_code": MATERIAL_RULE_BY_TYPE.get(application.financing_type, "R-MAT-001"),
        "rule_name": "材料完整性",
        "rule_category": "material",
        "result": "fail" if missing else "pass",
        "severity": "high" if missing else "low",
        "description": f"缺失材料：{', '.join(missing)}" if missing else "必需材料已覆盖。",
        "suggestion": "请补充缺失材料后重新核验。" if missing else "无需补正。",
    })
    results.extend([
        {
            "rule_code": "R-MAT-004",
            "rule_name": "企业名称一致性",
            "rule_category": "material",
            "result": "warning" if name_mismatch else "pass",
            "severity": "high" if name_mismatch else "low",
            "description": "材料中的申请企业名称与融资申请不一致。" if name_mismatch else "材料中的申请企业名称一致。",
            "suggestion": "核对合同、发票、确认文件中的企业全称。" if name_mismatch else "无需处理。",
        },
        {
            "rule_code": "R-MAT-005",
            "rule_name": "统一社会信用代码一致性",
            "rule_category": "material",
            "result": "warning" if code_mismatch else "pass",
            "severity": "high" if code_mismatch else "low",
            "description": "材料中的统一社会信用代码与申请企业不一致。" if code_mismatch else "统一社会信用代码一致。",
            "suggestion": "核对证照和交易材料中的统一社会信用代码。" if code_mismatch else "无需处理。",
        },
        {
            "rule_code": "R-MAT-006",
            "rule_name": "文件有效期检查",
            "rule_category": "material",
            "result": "warning" if expired_docs else "pass",
            "severity": "medium" if expired_docs else "low",
            "description": f"发现可能已过有效期或付款到期日已过的材料：{', '.join(expired_docs)}" if expired_docs else "未发现明显过期材料。",
            "suggestion": "补充最新有效版本或核心企业确认文件。" if expired_docs else "无需处理。",
        },
    ])
    low_conf = [f.document_type for f in fields if f.confidence < 0.75]
    results.append({
        "rule_code": "R-MAT-007",
        "rule_name": "Kimi 抽取低置信度",
        "rule_category": "material",
        "result": "manual_review" if low_conf else "pass",
        "severity": "medium" if low_conf else "low",
        "description": f"低置信度材料：{', '.join(low_conf)}" if low_conf else "抽取置信度满足预审阈值。",
        "suggestion": "建议客户经理人工复核字段。" if low_conf else "无需处理。",
    })
    return results
