# 链证通：供应链全景与材料智能核验平台

这是一个前后端分离的 Web 原型系统，面向银行供应链金融业务场景，用于供应链关系图谱展示、融资材料上传、Kimi 文档识别、字段结构化抽取、规则核验和核验报告生成。

## 技术栈

- 前端：React、TypeScript、Vite、Tailwind CSS、Apache ECharts、Axios、React Router、Zustand、React Dropzone
- 后端：FastAPI、SQLModel、SQLite、Pydantic、python-multipart、OpenAI Python SDK、python-dotenv
- Kimi：由后端通过 OpenAI Python SDK 调用，前端不直接接触 API Key

## 配置后端环境变量

```bash
cd backend
cp .env.example .env
```

编辑 `backend/.env`：

```bash
MOONSHOT_API_KEY=你的 Kimi API Key
MOONSHOT_BASE_URL=https://api.moonshot.cn/v1
KIMI_MODEL=kimi-k2.6
DATABASE_URL=sqlite:///./chainproof.db
UPLOAD_DIR=app/uploads
ALLOW_MOCK_KIMI=true
```

未配置 `MOONSHOT_API_KEY` 且 `ALLOW_MOCK_KIMI=true` 时，系统会使用 mock Kimi 结果，方便本地演示完整流程。生产或真实联调时请配置 Key，并按需将 `ALLOW_MOCK_KIMI=false`。

## 启动后端

```bash
cd backend
pip install -r requirements.txt
python -m app.seed.seed_data
uvicorn app.main:app --reload
```

后端地址：http://localhost:8000

常用接口：

- `GET /api/dashboard/summary`
- `GET /api/graph`
- `GET /api/applications`
- `POST /api/documents/upload`
- `POST /api/documents/{document_id}/auto-extract`
- `POST /api/applications/{application_id}/verify`
- `GET /api/applications/{application_id}/report`

## 启动前端

```bash
cd frontend
npm install
npm run dev
```

前端地址：http://localhost:5173

## 初始化演示数据

```bash
cd backend
python -m app.seed.seed_data
```

脚本会重置并生成：

- 100 家企业
- 150+ 条供应链关系
- 10 个融资申请
- 多份 mock 材料记录和抽取字段
- 循环交易、主体不一致、材料缺失、低置信度等演示风险场景

## 体验完整流程

1. 打开首页查看企业、申请、风险和最近核验概览。
2. 进入“供应链图谱”查看核心企业、供应商、经销商、物流企业、付款方、收款方之间的关系。
3. 进入“融资申请”选择一笔申请，查看详情或跳转上传材料。
4. 在“材料上传”选择融资申请，上传合同、发票、订单、物流、验收等文件。
5. 点击“Kimi 自动识别”，后端调用 Kimi 或 mock Kimi 完成材料类型识别和字段抽取。
6. 在“Kimi识别结果”查看 JSON、字段表、缺失字段和不确定字段。
7. 在“核验报告”点击“开始核验”，运行图谱、应收账款真实性和材料完整性规则。
8. 查看核验结论、风险等级、异常提示、补正清单和客户经理处理建议。

## 说明

- 系统不做授信决策，只提供材料预审、关系识别、风险提示和报告辅助。
- 不使用 PaddleOCR，不使用本地 OCR 模型。
- 上传文件保存在 `backend/app/uploads`。
- Kimi API Key 仅由后端环境变量读取。
