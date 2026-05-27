export type FinancingApplication = {
  id: number;
  application_no: string;
  applicant_enterprise_id: number;
  core_enterprise_id: number;
  applicant_name: string;
  core_enterprise_name: string;
  financing_type: string;
  amount: number;
  status: string;
  risk_score: number;
  created_at: string;
  updated_at: string;
};
