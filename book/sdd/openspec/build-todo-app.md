# Build Todo App using OpenSpec
---
- Create directory
```
mkdir todo-app
```
- Change to directory
```
cd todo-app
```
- Initialize OpenSpec
```
/openspec init --tools cursor
```
- Propose todo-app
```
/openspec:propose todo-app Build todo application. CRUD operations on each day task. Each task should have status and label. Status and label should have crud operation rather than hard coding
```
- Essential cli tool kit commands:
```
openspec list
openspec list --specs
openspec show <spec-name>
openspec status --change <name>
openspec validate <name>
openspec archive <name> --yes
openspec list --json
```
---
