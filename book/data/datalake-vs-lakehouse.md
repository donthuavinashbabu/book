# Datalake vs Lakehouse
---
- A Data Lake stores data. A Lakehouse makes it manageable.
- Both architectures use scalable object storage, but the real difference lies in how they manage, organize, and govern data.
---
## Here's a simplified breakdown:

### Data Lake
- Stores structured, semi-structured, and unstructured data.
- Supports formats like CSV, JSON, Parquet, and Avro.
- Uses schema-on-read for flexible data processing.
- Enables direct file access through different compute engines.
- Without a transactional layer, managing consistency, updates, and concurrent operations becomes challenging.

### Data Lakehouse
- Combines data lake flexibility with database-like management capabilities.
- Uses table formats such as Apache Iceberg, Delta Lake, and Apache Hudi.
- Supports ACID transactions, time travel, and schema evolution.
- Enables centralized governance through data catalogs.
- Allows compatible compute engines to access shared tables.
---
### The Lakehouse architecture typically consists of three layers:

1. Object Storage - Physical data files.
2. Table Format - Metadata and transaction management.
3. Catalog & Governance - Discovery and access management.
---
- The biggest difference isn't where the data is stored. It's how reliably that data can be accessed, updated, and governed.
---
![picture](img/datalake-vs-lakehouse.gif)