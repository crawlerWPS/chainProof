export type DocumentRecord = {
  id: number;
  application_id: number;
  file_name: string;
  file_ext: string;
  file_size: number;
  document_type: string;
  uploaded_at: string;
  upload_status: string;
  kimi_extract_status: string;
  extraction_method: string;
  review_status: string;
};
