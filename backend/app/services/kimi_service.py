import base64
import json
import mimetypes
from pathlib import Path
from openai import OpenAI
from app.config import get_settings
from app.prompts.document_type_prompt import DOCUMENT_TYPE_PROMPT
from app.prompts.general_extract_prompt import GENERAL_EXTRACT_PROMPT


class KimiService:
    def __init__(self) -> None:
        self.settings = get_settings()
        self.client = OpenAI(
            api_key=self.settings.moonshot_api_key or "missing",
            base_url=self.settings.moonshot_base_url,
        )

    def _mock_enabled(self) -> bool:
        return self.settings.allow_mock_kimi and not self.settings.moonshot_api_key

    def upload_file(self, file_path: str) -> str:
        if self._mock_enabled():
            return f"mock_{Path(file_path).stem}"
        with open(file_path, "rb") as f:
            created = self.client.files.create(file=f, purpose="file-extract")
        return created.id

    def get_file_content(self, file_id: str) -> str:
        if file_id.startswith("mock_"):
            return "模拟材料内容：采购合同，买方为华东智造核心有限公司，卖方为星河电子供应链有限公司，金额 1200000 元。"
        return self.client.files.content(file_id).text

    def classify_document_type(self, file_content: str) -> dict:
        if self._mock_enabled():
            text = file_content.lower()
            if "发票" in file_content or "invoice" in text:
                doc_type = "invoice"
            elif "订单" in file_content or "order" in text:
                doc_type = "order"
            elif "物流" in file_content or "运单" in file_content:
                doc_type = "logistics"
            elif "验收" in file_content or "签收" in file_content:
                doc_type = "acceptance"
            else:
                doc_type = "contract"
            return {"document_type": doc_type, "document_type_name": doc_type, "confidence": 0.86, "reason": "mock keyword match"}
        prompt = DOCUMENT_TYPE_PROMPT.replace("{{file_content}}", file_content[:12000])
        raw = self._chat(prompt)
        return self.safe_parse_json(raw)

    def extract_fields(self, file_content: str, document_type: str) -> dict:
        if self._mock_enabled():
            return {
                "document_type": document_type,
                "document_title": f"模拟{document_type}材料",
                "seller_name": "星河电子供应链有限公司",
                "seller_credit_code": "91310000MOCK000001",
                "buyer_name": "华东智造核心有限公司",
                "buyer_credit_code": "91310000MOCK000999",
                "payer_name": "华东智造核心有限公司",
                "payee_name": "星河电子供应链有限公司",
                "contract_no": "HT-2026-0001" if document_type == "contract" else None,
                "invoice_no": "FP-2026-0001" if document_type == "invoice" else None,
                "order_no": "DD-2026-0001" if document_type == "order" else None,
                "logistics_no": "WL-2026-0001" if document_type == "logistics" else None,
                "acceptance_no": "YS-2026-0001" if document_type == "acceptance" else None,
                "amount": 1200000,
                "tax_amount": 156000,
                "total_amount": 1356000,
                "goods_name": "工业控制模组",
                "quantity": 1200,
                "unit": "件",
                "unit_price": 1000,
                "sign_date": "2026-03-01",
                "invoice_date": "2026-03-15",
                "order_date": "2026-02-26",
                "delivery_date": "2026-03-20",
                "acceptance_date": "2026-03-24",
                "payment_due_date": "2026-06-30",
                "bank_account": "6222000000000000",
                "currency": "CNY",
                "confidence": 0.88,
                "missing_fields": [],
                "uncertain_fields": ["bank_account"],
            }
        prompt = GENERAL_EXTRACT_PROMPT.replace("{{document_type}}", document_type).replace("{{file_content}}", file_content[:12000])
        raw = self._chat(prompt)
        return self.safe_parse_json(raw)

    def extract_image_by_vision(self, image_path: str, prompt: str) -> dict:
        if self._mock_enabled():
            return self.extract_fields(Path(image_path).name, "other")
        path = Path(image_path)
        mime_type = mimetypes.guess_type(path.name)[0] or "image/png"
        image_data = base64.b64encode(path.read_bytes()).decode("utf-8")
        raw = self._chat_with_content([
            {"type": "text", "text": prompt},
            {"type": "image_url", "image_url": {"url": f"data:{mime_type};base64,{image_data}"}},
        ])
        return self.safe_parse_json(raw)

    def safe_parse_json(self, raw: str) -> dict:
        cleaned = raw.strip()
        if cleaned.startswith("```"):
            cleaned = cleaned.strip("`").strip()
            if cleaned.lower().startswith("json"):
                cleaned = cleaned[4:].strip()
        try:
            return json.loads(cleaned)
        except json.JSONDecodeError:
            return json.loads(self.repair_json(cleaned))

    def repair_json(self, raw: str) -> str:
        if self._mock_enabled():
            start = raw.find("{")
            end = raw.rfind("}")
            return raw[start : end + 1] if start >= 0 and end > start else "{}"
        prompt = f"请将以下内容修复为合法 JSON，只输出 JSON：\n{raw}"
        return self._chat(prompt)

    def _chat(self, prompt: str) -> str:
        return self._chat_with_content(prompt)

    def _chat_with_content(self, content) -> str:
        response = self.client.chat.completions.create(
            model=self.settings.kimi_model,
            messages=[{"role": "user", "content": content}],
            temperature=0,
        )
        return response.choices[0].message.content or "{}"
