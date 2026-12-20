[English](mechanism.md) · [繁體中文](mechanism.zh-TW.md)

# Mechanism contract (L2)
Use a tree for categories and a directed graph for mechanisms. Keep complete internal understanding separate from what is shown.
|Node ID|Type (data/actor/model/process/state/label/output/decision/constraint)|Definition|Source/evidence ID|Known or unknown|Required for audience?|
|---|---|---|---|---|---|
|Edge ID|From|To|Meaning (data flow/control/comparison/feedback/causal/contains)|Condition|Evidence ID|
|---|---|---|---|---|---|
|Stage|Inputs and ownership|Operation|Outputs and cardinality|Changes / stays fixed|Supervision or feedback|Conditions|
|---|---|---|---|---|---|---|
Explain each stage independently. Distinguish training/calibration/use/evaluation. What is the actual label? Who produces reference representations? Are parameters shared? Does an unknown answer enter training? What could invalidate the claim? If not a learned model, adapt these questions to the real mechanism. Mark omitted detail and why the next inference remains possible. Map node IDs to concepts and visual vocabulary. Unverified relations are not asserted as facts.
