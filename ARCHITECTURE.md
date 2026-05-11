# Architecture - Sorcerer Dungeon Roguelike

## Layers

### types/ (Pure type definitions)
- `map.py` - Grid coordinates, tile types, map structure
- `entity.py` - Player, monster, chest entity types
- `game.py` - Game state, level progression

### config/ (Constants, settings, environment)
- `settings.py` - Grid size (80x80), movement keys, HP restore range
- `difficulty.py` - Monster stats, spawn parameters

### utils/ (Pure helpers, no internal imports)
- `random.py` - Random utility functions
- `pathfinding.py` - Valid path checking (no internal imports)

### providers/ (Cross-cutting concerns)
- `input.py` - Keyboard input handling (WASD)
- `render.py` - Text-based rendering to console

### repo/ (Data access)
- `map_generator.py` - Map generation with guaranteed path
- `level_loader.py` - Level data persistence

### service/ (Business logic)
- `movement.py` - Player movement validation, wall collision
- `combat.py` - Monster combat resolution
- `treasure.py` - Chest interaction and HP restoration
- `level.py` - Level progression logic

### runtime/ (App lifecycle, orchestration)
- `game_loop.py` - Main game loop, event handling
- `state_manager.py` - Game state initialization

### ui/ (User-facing surfaces)
- `display.py` - HP display, monster stats UI
- `cli.py` - CLI entry point

## Dependencies

```
types ← config ← repo ← service ← runtime ← ui
                          ↖ providers ↗
                           ↖ utils ↗
```

All layers may import from layers they "may import from" per the architecture.
