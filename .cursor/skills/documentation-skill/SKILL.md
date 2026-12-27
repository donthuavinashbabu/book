---
name: documentation-skill
description: >-
  Writes and updates study documentation in this book repository using the
  existing README index, notes, image-folder, and code-sample patterns. Use
  when the user asks to document a topic, add or edit README.md or notes.md,
  add a topic folder, record references, or embed diagrams under book/.
---

# Book documentation

This repository is a personal study book. New documentation must look like the pages already here. Read the nearest existing README and notes before writing, then match that folder. This skill is the only documentation pattern for the repo.

## Before writing

1. Find the parent topic under `book/`. Read its `README.md`.
2. Read one sibling `README.md` and, if present, `notes.md`.
3. Decide the page type below. Write only that type.
4. After adding a folder or file, link it from the parent index.

Do not invent commands, URLs, course names, or diagram files. Leave a section empty when the user did not supply that material. Do not rewrite unrelated pages. When editing an existing file, keep its heading levels, bullet marker (`*` or `-`), indent, and separator (`------` or `---`).

## Page types

| Type | Path | Purpose |
|------|------|---------|
| Topic index | `<topic>/README.md` | Links to child folders, notes, and references |
| Study notes | `<topic>/notes.md` or another named `.md` | The actual notes |
| Image index | `<topic>/img/README.md` (or `imgs/`, `images/`) | Lists diagram files |
| Code sample | `<sample>/README.md` next to `pom.xml` or `build.gradle` | How to build and run that sample |
| Book index | `book/README.md` | Top-level topic list |

Root `README.md` only points at `book/README.md`. Do not add topics there.

Folder names are kebab-case (`key-management-service`, `spring-boot-2`). Link text is the human name, with the acronym expanded: `KMS - Key Management Service`.

## Topic index

Use this skeleton. Keep the heading words `Folders`, `Files`, and `References`. Keep this order and these separators.

```markdown
# Topic Name
------
- [Folders](#folders)
- [Files](#files)
- [References](#references)
---
# Folders
* [Child Name](child-folder/README.md)
---
## Files
* [Notes](notes.md)
---
## References
* Youtube - Video title - https://...
* Udemy - Course name
```

Rules:

- Always include all three sections: `Folders`, `Files`, and `References`. Include them even when the folder has no notes or other files.
- No subfolders: a single line `_No subfolders_` under `# Folders`, as in `book/aws/kms/README.md`.
- No notes or extra files yet: a single line `_No files_` under `## Files`, as in `book/devops/README.md`.
- No references yet: keep `## References` and leave it empty.
- Insert a new folder link in alphabetical order by the link text. Do not reorder entries that are already there.
- Insert a new file link in alphabetical order when that list is already alphabetical. Otherwise append it.
- A new top-level topic is also added, alphabetically, under `# Folders` in `book/README.md`.
- Reference lines for a new list use `* Source - Title - url`. If the existing list uses `[Title](url)`, match that list.
- Image-only folders omit the anchor block and `## References`. See `book/aws/images/README.md`.

## Study notes

Default shape for a new notes file:

```markdown
# Topic Name
------
# Section
* Point
	* Nested point
------
# Commands
* What the command does
```
command here
```
------
# Diagram
![picture](img/diagram-name.jpg)
```

Style:

- Short study notes: a definition, then why it matters, then the details.
- Bullets over essays. A short paragraph is fine for a definition.
- Expand an acronym the first time it appears.
- Commands go in fenced blocks with no language tag.
- Diagrams use alt text `picture` and a relative path: `![picture](img/name.jpg)`.
- Put the image in the topic image folder. Reuse that topic's existing folder name (`img`, `imgs`, or `images`). A new topic uses `img/`.
- `------` separates major sections.
- Advantages and disadvantages are nested bullets under those labels.
- Correct spelling in new text. Do not mass-edit typos in older notes unless asked.

## Image index

```markdown
# img
------
- [Folders](#folders)
- [Files](#files)
---
# Folders
_No subfolders_
---
## Files
* [diagram-name.jpg](diagram-name.jpg)
```

List real files only. Skip `# Folders` content other than `_No subfolders_` when there are no child folders. If child image folders exist, link each `README.md` and drop the `_No subfolders_` line.

## Code sample

Use `##` sections, and only the sections that apply. Match the nearby sample README (for example `book/spring-boot/spring-boot-2/hello-world/README.md`).

Typical order:

1. `# Sample Title`
2. `## Requirement`
3. `## Pre Requisites`
4. `## Maven Command` and `## Gradle Command` when both builds exist
5. `## Dependencies` with links to `pom.xml` and `build.gradle`
6. `## Properties` and `## API` or `## Postman collection` when those files exist
7. `## Files` linking the main classes
8. `## Exception` with the error text in a fence, then each solution
9. Run sections: IDE, Maven, Gradle, package, execute jar

Command fences have no language tag. Jar paths in this repo use backslashes (`target\app.jar`, `build\libs\app.jar`). Gradle commands use `gradlew`.

Link the sample from the parent topic `## Files` or `# Folders` list, using the same index rules as any other child.

## Checklist

- [ ] Parent `README.md` read, and one sibling page read
- [ ] New folder is kebab-case and contains a topic-index `README.md` with `Folders`, `Files`, and `References`
- [ ] Empty `Folders` uses `_No subfolders_`; empty `Files` uses `_No files_`
- [ ] Notes, images, and sample pages use the matching skeleton
- [ ] Parent index links the new folder or file
- [ ] A brand-new topic is linked from `book/README.md`
- [ ] No invented references, commands, or images
- [ ] Existing pages were not restyled
