export type ExtractionResult = {
  document_id: number;
  document_type: string;
  raw_json: Record<string, unknown>;
  confidence: number;
  missing_fields: string[];
  uncertain_fields: string[];
};
