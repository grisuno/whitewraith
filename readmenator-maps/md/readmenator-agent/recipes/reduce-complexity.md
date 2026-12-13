# Recipe: Reduce File Complexity

Target hotspot: `core/ww_launch.c`
(complexity 1.0, centrality 0.8)

1. Read dependents: `grep -n 'core/ww_launch.c' readmenator-agent/ARCHITECTURE*.md`
2. Extract functions/classes into new files in the same subsystem
3. Update imports
4. Regenerate: `readmenator .`
