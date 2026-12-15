import { PSAClient } from "../src/index.js";

const client = new PSAClient({ apiKey: "test-key" });
void client.autographfactsGallery({"subject_id": "sample"});
void client.request("psa-autographfacts-gallery", {"subject_id": "sample"});
const streamResponse: Promise<Response> = client.request("psa-autographfacts-gallery", {"subject_id": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("psa-autographfacts-gallery", {"subject_id": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.autographfactsGallery({"subject_id": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("psa-autographfacts-gallery", {"subject_id": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("psa-autographfacts-gallery", {"subject_id": "sample"}, { responseType: "text" });
void rawText;


void client.autographfactsCategories();
void client.request("psa-autographfacts-categories");
// @ts-expect-error The selected operation requires its documented params.
void client.autographfactsGallery();
