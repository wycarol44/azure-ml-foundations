```mermaid
flowchart TD
    A["Define Intended Use"] --> B["Identify Risks"]
    B --> C["Develop Model"]
    C --> D["Technical Testing"]
    D --> E["Edge Case & Adversarial Testing"]
    E --> F["Social Impact Simulation"]
    F --> G{"Risk Acceptable?"}
    G -->|No| H["Redesign / Retrain / Restrict"]
    H --> D
    G -->|Yes| I["Controlled Deployment"]
    I --> J["Human Oversight & Monitoring"]
    J --> K{"Unexpected Harm?"}
    K -->|Yes| L["Stop / Rollback / Investigate"]
    L --> B
    K -->|No| J
```
