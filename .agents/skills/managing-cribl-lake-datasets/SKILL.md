---
name: managing-cribl-lake-datasets
description: Plan or change a Cribl Lake Dataset, Storage Location, retention or partition choices, and verify ingestion from Stream or Lake Direct Access.
---

# Manage a Cribl Lake Dataset

Identify the workspace, storage location, Dataset ID and ingest path. For a new Dataset in **Lake > Datasets**, choose an ID that is unique across Lake and Search. The ID is permanent. Record the required retention, expected query filters and storage format. If using partitions, prefer frequently filtered, populated fields with a modest number of distinct values. For example, a small fixed set of service names is a better partition candidate than a unique request ID. [Manage Lake Datasets](https://docs.cribl.io/lake/managing-datasets/)

For a retention change, read the current value and check whether it is fixed on a built-in Dataset or inherited from the storage location. Reducing retention applies to existing events. Lake counts from the date data was uploaded and saved. Shortening 90 days to 30 puts data saved more than 30 days ago at risk. A six-month-old event uploaded yesterday is still inside the new window. Before saving, establish that the specific scope and loss are authorized and identify the dates the user still needs. For a required historical copy, verify its date coverage, independent retention and readability before shortening the original window. Restoring a setting cannot recover expired events. [Lake Datasets](https://docs.cribl.io/lake/datasets/) · [Changing retention](https://docs.cribl.io/lake/managing-datasets/)

## Match the ingest path to storage

For customer-owned S3 or Azure [Storage Locations](https://docs.cribl.io/lake/storage-locations/), verify Enterprise eligibility, the selected location and which Datasets share it. A default retention on an Azure location prevents a Dataset override. Check the actual setting before proposing a change. To query existing external objects in place, use [Search federation](../connecting-cribl-search-datasets/SKILL.md).

For [Direct Access](https://docs.cribl.io/lake/direct-access/), identify the sender, Source type and target Dataset. A Workspace supports one Source of each type. [HTTP Direct Access](https://docs.cribl.io/lake/direct-access-http/) supports up to ten Datasets on that Source, each in the default Cribl Lake storage location. Verify the existing associations and **Ready** status. If the Source is full, preserve existing feeds and review another ingest path. Trace the sender response and Dataset association, then use step 3 below to verify storage. This path bypasses Stream, so there is no Stream Route or Worker revision to verify.

## Verify a Stream-to-Lake path

1. Identify the Stream Worker Group, Lake Destination output ID and the selected Lake Dataset. Record the effective Route or QuickConnect connection. The output ID and the Dataset ID serve different purposes. [Cribl Lake Destination](https://docs.cribl.io/stream/destinations-cribl-lake/)
2. Read back the saved Dataset settings. If the task includes a Stream configuration change, verify the deployed revision using [Deploy Stream changes](../deploying-cribl-stream-changes/SKILL.md).
3. Identify an existing event unique to this send, or generate a fresh marker (for example a UUID) for each authorized synthetic send. Record the ID, send time and event timestamp. For a Dataset named `ops_events` and an ingested field named `test_id`, replace the placeholder with the actual ID and select a Search window covering the event timestamp.

   ```kusto
   dataset="ops_events"
   | where test_id == "<actual-event-id>"
   | limit 5
   ```

   Record the completed job ID, effective time window, observed marker and event time. A receipt from an earlier send with a reused marker leaves the current send unverified. Look for an independent ID or distinguishing fields in the current output event and correlate those with the stored record. For an empty or partial result, check the Dataset, fields, event time and Destination health, then inspect the [Search job details](../querying-cribl-search/SKILL.md). [Search Cribl Lake](https://docs.cribl.io/lake/search-cribl-lake/)
