# Memory Engine

## Overview

Memory Engine stores knowledge and remembers it across executions.

---

## Features

- Persistent memory
- Teach new concepts
- Query stored concepts
- JSON-based storage

---

## Files

- memory_manager.py
- query_engine.py

---

## Usage

```bash
python query_engine.py
```

---

## Example

Teach:

```text
Python -> Programming Language
```

Output:

```text
✓ Memory Added
```

Ask:

```text
Python
```

Output:

```text
Python = Programming Language
```

---

## Memory File

```json
{
    "python": "Programming Language",
    "flask": "Python Framework"
}
```

---

## Future Improvements

- Relationships
- Search
- Knowledge Graph
- AI Suggestions
- Context Memory
- Memory Ranking