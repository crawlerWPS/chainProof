GENERAL_EXTRACT_PROMPT = """你是银行供应链金融材料字段抽取助手。

请从以下材料内容中抽取结构化字段。该材料类型为：{{document_type}}。

要求：
1. 只输出合法 JSON。
2. 不要输出 Markdown。
3. 不要输出解释文字。
4. 如果某个字段无法识别，请填 null。
5. 日期统一使用 YYYY-MM-DD。
6. 金额统一使用数字，不要带逗号和货币符号。
7. 企业名称必须尽量保留原文全称。
8. 如果存在不确定字段，请放入 uncertain_fields。
9. 请给出 confidence，范围为 0 到 1。

输出 JSON 格式如下：
{
  "document_type": "{{document_type}}",
  "document_title": null,
  "seller_name": null,
  "seller_credit_code": null,
  "buyer_name": null,
  "buyer_credit_code": null,
  "payer_name": null,
  "payee_name": null,
  "contract_no": null,
  "invoice_no": null,
  "order_no": null,
  "logistics_no": null,
  "acceptance_no": null,
  "amount": null,
  "tax_amount": null,
  "total_amount": null,
  "goods_name": null,
  "quantity": null,
  "unit": null,
  "unit_price": null,
  "sign_date": null,
  "invoice_date": null,
  "order_date": null,
  "delivery_date": null,
  "acceptance_date": null,
  "payment_due_date": null,
  "bank_account": null,
  "currency": "CNY",
  "confidence": 0.0,
  "missing_fields": [],
  "uncertain_fields": []
}

材料内容如下：
{{file_content}}
"""
