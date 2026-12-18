# PersonalAI 2.0 — deployment/docker-compose.yaml (read 2026-11-22, HEAD fb65119)

File: prep-2026-11-22/personalai-repo/deployment/docker-compose.yaml
Note: a second compose file exists at personalai-repo/tests/docker-compose.yaml (not read in Phase 0).
No .env file present in personalai-repo/deployment/ (listing 22/11: README.md, docker-compose.yaml,
empty_workspace.Dockerfile, legacy/, mlflow/, raw_requirements.txt, requirements.txt, workspace.Dockerfile).
All volume paths use ${VAR} with no defaults — `docker compose up` fails without a .env defining them.

## Active services: 15 (milvus is commented out)

| # | Service | Image | Notes |
|---|---------|-------|-------|
| 1 | neo4j | neo4j:5.21.0-enterprise | ENTERPRISE licence; NEO4J_ACCEPT_LICENSE_AGREEMENT=yes; ports 7474/7680; mem limit 8G / reservation 4G |
| 2 | blazegraph | lyrasis/blazegraph:2.1.4 | ports 8889/9999; 8G / 4G |
| 3 | falkordb | falkordb/falkordb:latest | unpinned `latest`; ports 6379/3000; 10G / 5G |
| 4 | opensearch | opensearchproject/opensearch:2.11.0 | ports 9200/9600; 10G / 5G |
| 5 | elasticsearch | docker.elastic.co/elasticsearch/elasticsearch:8.11.1 | port 9201; 10G / 5G |
| 6 | weaviate | semitechnologies/weaviate:1.30.17 | ports 8083/50051; 10G / 5G |
| 7 | qdrant | qdrant/qdrant (unpinned) | ports 6333/6334; 10G / 5G |
| 8 | mysql | mysql:8.0 | port 3306; 10G / 5G |
| 9 | postgresql | postgres:16 | port 5432; 10G / 5G |
| 10 | mongo | mongo:7.0.9 | port 27017; 10G / 5G |
| 11 | redis | redis:latest (unpinned) | port 6380; 8G / 4G |
| 12 | workspace | m.menschikov/workspace:v13 | PERSONAL image (build from workspace.Dockerfile in same dir); network_mode host; REQUIRES NVIDIA GPU (nvidia driver, ${WORKSPACE_DEVICE_ID}); 32G / 24G, 16 CPU limit |
| 13 | empty_workspace | m.menschikov/empty_workspace:v1 | PERSONAL image (build from empty_workspace.Dockerfile); 8G / 4G |
| 14 | ollama_metrics_proxy | m.menschikov/ollama_metrics_proxy:v1 | PERSONAL image; network_mode host; 8G / 4G |
| 15 | ollama_agent | ollama/ollama:0.24.0 | port 11437; REQUIRES NVIDIA GPU (${OLLAMA_DEVICE_ID}); 32G / 16G, 8 CPU limit |

## Totals (sum of deploy.resources in this file)
- Memory limits: 184 GB; memory reservations: 100 GB
- CPU limits: 51 CPUs
- 2 services require an NVIDIA GPU (workspace, ollama_agent).

## Consequence
The full stack as shipped CANNOT run on a typical personal machine (16–32 GB RAM, 4–8 CPU).
P0 must define a minimal subset (e.g. neo4j + qdrant + ollama only, or fewer) and document it;
the paper's "6 components" description does not match this compose file. Prior verification
(12/11) counted 14 services; this HEAD has 15 active services (milvus commented out in both
counts is not the difference — recount on 22/11 gives 15; the 12/11 count of 14 may have
excluded one service or the file changed with the 21/11 commit).
