# Architecture

Issue predicted path → reorder buffer → branch resolution → squash younger entries or retire in order

Abstract ROB event model with nested unresolved branches, bounded capacity and in-order retirement. Wrong-path writes never reach architectural registers. Caller supplies predictions and computed values; no ISA execution, timing pipeline, predictor, memory or precise exceptions yet.
