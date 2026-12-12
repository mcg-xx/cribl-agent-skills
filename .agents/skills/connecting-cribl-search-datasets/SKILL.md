---
name: connecting-cribl-search-datasets
description: Connect Cribl Search to existing external data in place by setting up a Dataset Provider and federated Dataset. Use for provider access, Dataset scope, or verifying that a known external record is searchable.
---

# Connect external data to Cribl Search

Identify the Workspace, external service, resource to search, and whether the user wants a plan or a saved configuration. Choose a known record in that scope with an identifier and event time. For object storage, also record its bucket or container, full key, format and partition layout. Use the provider-specific guide for the target deployment and release. [Connect to external data](https://docs.cribl.io/search/connect-to-data/)

## Set up the connection

1. In **Data > Dataset Providers**, look for a compatible provider that already has the required access. If a new connection is needed, choose **Add Provider**, select the external service and configure its documented authentication. For example, an Azure Blob SAS URL is container-specific and requires read and list permissions. Keep credential values in the deployment's credential store. [Azure Blob provider settings](https://docs.cribl.io/search/set-up-azure-blob/)
2. In **Data > Datasets**, select the federated Dataset option available in the Workspace, choose a Dataset ID unique across Search and Lake, and select the intended Provider ID. Scope the Dataset to the requested resources. For a planning request, return the proposed provider and Dataset settings. Before an authorized update, preserve the current configuration and available revision and check which Datasets depend on a shared provider. After saving, read back the association and scope. [S3 Provider and Dataset settings](https://docs.cribl.io/search/set-up-s3/)

### Example using an S3 prefix

Suppose the operator wants to search NDJSON records under `s3://example-logs/payments/`. With IAM role authentication, use the trust policy from the target Workspace's provider dialog and match its external ID. Verify bucket listing for the required prefix and object reads for matching keys. The Dataset's path narrows searches, while the AWS permissions control what the provider can access. [Grant access to AWS](https://docs.cribl.io/search/aws-access/)

For Dataset `payments_archive`, enter `example-logs/payments/` as the **Bucket path**. Check it against a known object key such as `payments/day-01.ndjson`. Use partition tokens only where they match the stored layout. On v1, a Path filter accepts a JavaScript expression. For v2 where available, select a matching file glob and its Datatype, such as Cribl NDJSON. [Configure S3 paths and filters](https://docs.cribl.io/search/set-up-s3/)

For a [federated v2](https://docs.cribl.io/search/federated-v2/) migration, verify support for the provider and file formats. Translate each approved path to its glob and Datatype. A v1 expression may also enforce exclusions. Compare included and excluded keys, parsed fields, types, timestamps, skipped objects and counts over the same absolute window. Preserve the existing definition and consumers until parity is established.

## Verify the Dataset

Select an absolute interval covering the known record's event time. For example, if the record contains a unique parsed field `request_id`, substitute its actual value in this query.

```kusto
dataset="payments_archive"
| where request_id == "example-payment-103"
| limit 1
```

Inspect the completed job. Report its ID, effective time range, and the matching event ID and source object where available. If no row appears, check object discovery against the known key, path filters and partition times. For a discovered object, inspect skip reasons, read errors, Datatype and event timestamp before changing scope. A saved Dataset establishes configuration. A returned known record establishes search access for that record. For further query or job diagnosis, pass the Dataset ID, effective interval, job ID and findings to [Query Cribl Search](../querying-cribl-search/SKILL.md). [Search job details](https://docs.cribl.io/search/search-details/)
