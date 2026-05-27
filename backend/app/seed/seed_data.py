from datetime import date, timedelta
from random import choice, randint, random, seed, sample
from sqlmodel import Session, delete, select
from app.database import create_db_and_tables, engine
from app.models.application import FinancingApplication
from app.models.document import Document
from app.models.enterprise import Enterprise
from app.models.extracted_field import ExtractedField
from app.models.relation import SupplyChainRelation
from app.models.verification import VerificationResult

seed(20260526)

INDUSTRIES = ["电子制造", "汽车零部件", "新能源", "医药流通", "装备制造", "消费品", "化工材料"]
REGIONS = ["上海", "苏州", "杭州", "南京", "深圳", "广州", "合肥", "宁波", "成都", "武汉"]


def enterprise_name(prefix: str, index: int) -> str:
    suffix = choice(["科技", "制造", "供应链", "贸易", "物流", "实业", "材料"])
    return f"{prefix}{index:02d}{suffix}有限公司"


def add_enterprises(session: Session) -> list[Enterprise]:
    specs = [
        ("核心企业", 5, "core_company", True, "核心企业"),
        ("一级供应商", 25, "supplier", False, "一级供应商"),
        ("二级供应商", 35, "supplier", False, "二级供应商"),
        ("经销商", 15, "dealer", False, "经销商"),
        ("物流企业", 10, "logistics", False, "物流企业"),
        ("付款收款方", 10, choice(["payer", "payee"]), False, "资金方"),
    ]
    enterprises: list[Enterprise] = []
    idx = 1
    for prefix, count, etype, is_core, role in specs:
        for n in range(1, count + 1):
            real_type = etype() if callable(etype) else etype
            enterprise = Enterprise(
                name=enterprise_name(prefix, n),
                credit_code=f"91310000CP{idx:010d}",
                enterprise_type=real_type,
                industry=choice(INDUSTRIES),
                region=choice(REGIONS),
                role_type=role,
                is_core=is_core,
                risk_level=choice(["low", "low", "medium", "high"]),
            )
            enterprises.append(enterprise)
            idx += 1
    session.add_all(enterprises)
    session.commit()
    return session.exec(select(Enterprise)).all()


def add_relations(session: Session, enterprises: list[Enterprise]) -> None:
    cores = [e for e in enterprises if e.enterprise_type == "core_company"]
    suppliers = [e for e in enterprises if e.enterprise_type == "supplier"]
    dealers = [e for e in enterprises if e.enterprise_type == "dealer"]
    logistics = [e for e in enterprises if e.enterprise_type == "logistics"]
    payers = [e for e in enterprises if e.enterprise_type in {"payer", "payee"}]
    relation_types = ["supply", "logistics", "payment", "receivable", "related_party"]
    relations = []
    for _ in range(155):
        rtype = choice(relation_types)
        if rtype == "supply":
            source, target = choice(suppliers), choice(cores + dealers)
        elif rtype == "logistics":
            source, target = choice(logistics), choice(cores + suppliers + dealers)
        elif rtype in {"payment", "receivable"}:
            source, target = choice(payers + cores), choice(suppliers + dealers)
        else:
            source, target = sample(enterprises, 2)
        abnormal = random() < 0.12
        relations.append(
            SupplyChainRelation(
                source_enterprise_id=source.id,
                target_enterprise_id=target.id,
                relation_type=rtype,
                amount=randint(20, 900) * 10000,
                start_date=date.today() - timedelta(days=randint(20, 620)),
                end_date=date.today() + timedelta(days=randint(20, 240)),
                frequency=randint(1, 18),
                invoice_count=randint(0, 40),
                contract_count=randint(0, 12),
                is_abnormal=abnormal,
                abnormal_reason="短期新增交易方或关联交易过密" if abnormal else "",
            )
        )
    # Deterministic cycle for demo risk.
    a, b, c = suppliers[0], suppliers[1], cores[0]
    relations.extend([
        SupplyChainRelation(source_enterprise_id=a.id, target_enterprise_id=b.id, relation_type="related_party", amount=3000000, start_date=date.today(), end_date=date.today(), frequency=8, invoice_count=3, contract_count=2, is_abnormal=True, abnormal_reason="循环交易链条 A-B-C-A"),
        SupplyChainRelation(source_enterprise_id=b.id, target_enterprise_id=c.id, relation_type="receivable", amount=4200000, start_date=date.today(), end_date=date.today(), frequency=6, invoice_count=6, contract_count=2, is_abnormal=True, abnormal_reason="循环交易链条 A-B-C-A"),
        SupplyChainRelation(source_enterprise_id=c.id, target_enterprise_id=a.id, relation_type="payment", amount=3900000, start_date=date.today(), end_date=date.today(), frequency=5, invoice_count=4, contract_count=1, is_abnormal=True, abnormal_reason="循环交易链条 A-B-C-A"),
    ])
    session.add_all(relations)
    session.commit()


def add_applications(session: Session, enterprises: list[Enterprise]) -> None:
    cores = [e for e in enterprises if e.enterprise_type == "core_company"]
    suppliers = [e for e in enterprises if e.enterprise_type == "supplier"]
    statuses = ["passed"] * 3 + ["need_supplement"] * 4 + ["reviewing"] * 2 + ["need_supplement"]
    apps = []
    for i in range(10):
        apps.append(
            FinancingApplication(
                application_no=f"CP2026{i+1:04d}",
                applicant_enterprise_id=suppliers[i].id,
                core_enterprise_id=cores[i % len(cores)].id,
                financing_type=choice(["factoring", "receivable_pledge", "order_financing", "inventory_financing"]),
                amount=randint(80, 500) * 10000,
                status=statuses[i],
                risk_score=[18, 22, 30, 48, 55, 62, 64, 70, 74, 86][i],
            )
        )
    session.add_all(apps)
    session.commit()
    apps = session.exec(select(FinancingApplication)).all()
    for i, app in enumerate(apps):
        doc_types = ["contract", "invoice", "order", "logistics", "acceptance", "payment_confirmation"]
        if i in {3, 4, 5, 6}:
            doc_types = ["contract", "invoice", "order"]
        for dtype in doc_types:
            doc = Document(
                application_id=app.id,
                file_name=f"{app.application_no}_{dtype}.txt",
                file_path=f"app/uploads/mock_{app.application_no}_{dtype}.txt",
                file_ext="txt",
                file_size=1024,
                document_type=dtype,
                kimi_extract_status="success",
                extraction_method="mock",
                review_status="extracted",
                kimi_raw_content=f"模拟{dtype}材料",
            )
            session.add(doc)
            session.commit()
            session.refresh(doc)
            amount = app.amount / 0.75
            if i in {7, 8} and dtype == "invoice":
                seller = "主体不一致供应链有限公司"
            else:
                seller = session.get(Enterprise, app.applicant_enterprise_id).name
            field = ExtractedField(
                document_id=doc.id,
                document_type=dtype,
                document_title=f"{dtype}演示材料",
                seller_name=seller,
                seller_credit_code=session.get(Enterprise, app.applicant_enterprise_id).credit_code,
                buyer_name=session.get(Enterprise, app.core_enterprise_id).name,
                buyer_credit_code=session.get(Enterprise, app.core_enterprise_id).credit_code,
                payer_name=session.get(Enterprise, app.core_enterprise_id).name,
                payee_name=session.get(Enterprise, app.applicant_enterprise_id).name,
                contract_no=f"HT-{app.application_no}",
                invoice_no="DUP-INV-0001" if i == 9 else f"FP-{app.application_no}-{dtype}",
                order_no=f"DD-{app.application_no}",
                logistics_no=f"WL-{app.application_no}",
                acceptance_no=f"YS-{app.application_no}",
                amount=amount,
                tax_amount=amount * 0.13,
                total_amount=amount * 1.13,
                goods_name="工业控制模组",
                quantity=1000,
                unit="件",
                unit_price=amount / 1000,
                sign_date=date(2026, 3, 1),
                invoice_date=date(2026, 3, 15),
                order_date=date(2026, 2, 26),
                delivery_date=date(2026, 3, 20),
                acceptance_date=date(2026, 3, 24),
                payment_due_date=date(2026, 7, 15),
                confidence=0.68 if i in {5, 6} else 0.88,
                raw_json="{}",
            )
            session.add(field)
            session.commit()


def reset_and_seed() -> None:
    create_db_and_tables()
    with Session(engine) as session:
        for model in [VerificationResult, ExtractedField, Document, FinancingApplication, SupplyChainRelation, Enterprise]:
            session.exec(delete(model))
        session.commit()
        enterprises = add_enterprises(session)
        add_relations(session, enterprises)
        add_applications(session, enterprises)
        print("Seed complete: enterprises>=100, relations>=150, applications=10")


if __name__ == "__main__":
    reset_and_seed()
