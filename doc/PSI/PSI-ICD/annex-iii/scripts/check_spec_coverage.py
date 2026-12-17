#!/usr/bin/env python3

"""Check that the technical specification covers every class and attribute of the UML model.

For every class in the UML diagrams:
  1. the specification has a heading for it
  2. the class inventory table lists it

For every attribute of these classes, in the section of its class:
  3. the attribute table (the one with a "Domain" column) lists it
  4. its source is documented: either in the table with a "Source" column, or in a
     "**Source:**" paragraph that is annotated with the attributes it covers:

         <!-- sources: format, pointType -->

         **Source:** `FV` commercial vendors ...

     ("**Dependencies and provenance:**" is accepted as well.)

It also works in the other direction and reports classes and attributes that are in the
specification but not in the UML, and names in source tables or annotations that do not exist.

The script checks that a source is stated, not that the source is correct or complete.

Finally, every name in a "Field", "Fields" or "Adds" column of the taxonomy baseline must be an
attribute or a class of the specification, so that renamed or removed fields are caught there.
Every class of the specification must be named in exactly one comment of the data model,
either under the section that covers it or in the list of classes without a section:

    <!-- classes: AccessProfile, ArchiveAccess, TaskingAccess -->
    <!-- no section: AngleRange, Duration -->

Usage: python check_spec_coverage.py [--spec FILE] [--uml DIR] [--taxonomy FILE] [--model FILE]
Exit code: 0 = no findings, 1 = findings, 2 = input could not be read.
"""

import argparse
from dataclasses import dataclass, field
from pathlib import Path
import re
import sys


ANNEX = Path(__file__).resolve().parents[1]

UML_CLASS = re.compile(r"^\s*(?:abstract\s+)?class\s+(\w+)\s*(<<valueType>>)?\s*(\{)?")
UML_ATTRIBUTE = re.compile(r"^\s*\+\s*(\w+)\s*:\s*(\w+)")
UML_COMPOSITION = re.compile(r'^\s*(\w+)\s+"[^"]*"\s+\*--\s+"[^"]*"\s+(\w+)')

HEADING = re.compile(r"^#{2,4}\s+(?:Root class:\s*)?([A-Z]\w+)\s*(?:\*\(.*?\)\*)?\s*(?:\{#.*\})?\s*$")
ANY_HEADING = re.compile(r"^#{1,6}\s")
CELL_SEPARATOR = re.compile(r"(?<!\\)\|")
SOURCE_PARAGRAPH = re.compile(r"^\*\*(Source|Dependencies and provenance):\*\*")
SOURCE_COMMENT = re.compile(r"^<!--\s*sources:\s*(.*?)\s*-->\s*$")
CLASSES_COMMENT = re.compile(r"^<!--\s*(?:classes|no section):\s*(.*?)\s*-->\s*$")


@dataclass
class UmlClass:
    file: str
    line: int
    value_type: bool = False
    attributes: dict[str, str] = field(default_factory=dict)  # name -> "file:line"
    attribute_types: set[str] = field(default_factory=set)
    parts: list[tuple[str, str]] = field(default_factory=list)  # composed (class, "file:line")


@dataclass
class SpecClass:
    line: int
    attributes: dict[str, tuple[int, str]] = field(default_factory=dict)  # name -> (line, type)
    source_cells: list[tuple[int, str]] = field(default_factory=list)
    source_comments: list[tuple[int, str]] = field(default_factory=list)
    source_paragraphs: list[int] = field(default_factory=list)


def read_uml(folder: Path) -> dict[str, UmlClass]:
    classes: dict[str, UmlClass] = {}
    compositions: list[tuple[str, str, str]] = []
    for path in sorted(folder.glob("*.puml")):
        current = None
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if line.lstrip().startswith("'"):
                continue
            where = f"{path.name}:{number}"
            if match := UML_CLASS.match(line):
                # A class can be drawn in several diagrams; only one of them has its attributes.
                entry = classes.setdefault(match[1], UmlClass(path.name, number))
                entry.value_type |= bool(match[2])
                current = entry if match[3] else None
            elif line.strip() == "}":
                current = None
            elif current and (match := UML_ATTRIBUTE.match(line)):
                current.attributes[match[1]] = where
                current.attribute_types.add(match[2])
            elif match := UML_COMPOSITION.match(line):
                compositions.append((match[1], match[2], where))
    for owner, part, where in compositions:
        if owner in classes and part in classes:
            classes[owner].parts.append((part, where))
    return classes


def split_row(line: str) -> list[str]:
    return [cell.strip() for cell in CELL_SEPARATOR.split(line.strip())[1:-1]]


def read_spec(path: Path) -> tuple[dict[str, SpecClass], dict[str, int], list[str]]:
    """Return the classes by heading, the classes in the inventory table, and format errors."""
    classes: dict[str, SpecClass] = {}
    inventory: dict[str, int] = {}
    errors: list[str] = []
    current = None
    header = None
    pending_comment = None

    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if pending_comment and line.strip():
            if not SOURCE_PARAGRAPH.match(line):
                errors.append(f"line {pending_comment}: 'sources' comment is not followed by a source paragraph")
            pending_comment = None

        if ANY_HEADING.match(line):
            match = HEADING.match(line)
            current = classes.setdefault(match[1], SpecClass(number)) if match else None

        if not line.startswith("|"):
            header = None
            if match := SOURCE_COMMENT.match(line):
                pending_comment = number
                if current:
                    current.source_comments.append((number, match[1]))
            elif current and SOURCE_PARAGRAPH.match(line):
                current.source_paragraphs.append(number)
            continue

        cells = split_row(line)
        if header is None:
            header = cells
            continue
        if all(re.fullmatch(r":?-+:?", cell) for cell in cells):
            continue
        if header[:2] == ["Class", "Kind"]:
            for name in re.findall(r"`(\w+)`", cells[0]):
                inventory[name] = number
        elif current and header[0] == "Attribute" and "Domain" in header:
            for name in re.findall(r"`(\w+)`", cells[0]):
                current.attributes[name] = (number, cells[1])
        elif current and header[0] == "Attribute" and "Source" in header:
            source = cells[header.index("Source")] if len(cells) == len(header) else ""
            if source in ("", "—", "-"):
                errors.append(f"line {number}: source table row without a source: {cells[0]}")
            else:
                current.source_cells.append((number, cells[0]))
    if pending_comment:
        errors.append(f"line {pending_comment}: 'sources' comment is not followed by a source paragraph")
    return classes, inventory, errors


def read_taxonomy_fields(path: Path) -> list[tuple[int, str]]:
    """Return the cells of the "Field", "Fields" and "Adds" columns of the taxonomy tables."""
    cells_found: list[tuple[int, str]] = []
    header = None
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = line.lstrip("> ")
        if not line.startswith("|"):
            header = None
            continue
        cells = split_row(line)
        if header is None:
            header = cells
            continue
        if all(re.fullmatch(r":?-+:?", cell) for cell in cells) or len(cells) != len(header):
            continue
        cells_found.extend((number, cells[i]) for i, name in enumerate(header) if name in ("Field", "Fields", "Adds"))
    return cells_found


def read_model_classes(path: Path) -> list[tuple[int, str]]:
    """Return the class names in the "classes" and "no section" comments of the data model."""
    names: list[tuple[int, str]] = []
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if match := CLASSES_COMMENT.match(line):
            names.extend((number, name.strip()) for name in match[1].split(",") if name.strip())
    return names


def resolve_names(cell: str, known: set[str]) -> tuple[set[str], list[str]]:
    """Expand the shorthand of a source table cell into attribute names.

    `neszMin` / `Max`  -> neszMin, neszMax
    `pixelSpacing*`    -> every attribute starting with pixelSpacing
    """
    found: set[str] = set()
    unknown: list[str] = []
    previous = ""
    for token in re.findall(r"`([\w*]+)`", cell):
        if token.endswith("*"):
            matches = {name for name in known if name.startswith(token[:-1])}
        elif token in known:
            matches = {token}
            previous = token
        else:
            matches = {
                name
                for name in known
                if name.endswith(token) and name != token and previous.startswith(name[: -len(token)])
            }
        found |= matches
        if not matches:
            unknown.append(token)
    return found, unknown


def check(uml: dict[str, UmlClass], spec_path: Path, taxonomy_path: Path, model_path: Path) -> dict[str, list[str]]:
    spec, inventory, errors = read_spec(spec_path)
    findings: dict[str, list[str]] = {
        "Class without a heading in the specification": [],
        "Class missing in the class inventory table": [],
        "Attribute missing in the attribute table": [],
        "Attribute without a documented source": [],
        "In the specification but not in the UML": [],
        "Unknown names and format errors": errors,
        "Taxonomy field not in the specification": [],
        "Data model: class not covered, covered twice, or unknown": [],
    }
    no_heading, no_inventory, no_attribute, no_source, not_in_uml, unknown_names, taxonomy_unknown, model_coverage = (
        findings.values()
    )

    # Group headings such as "Processing" match HEADING too; they have no attributes and are not classes.
    spec_classes = {name for name, section in spec.items() if section.attributes or name in uml or name in inventory}
    seen: dict[str, int] = {}
    for number, name in read_model_classes(model_path):
        if name not in spec_classes:
            model_coverage.append(f"{model_path.name}:{number}: '{name}' is not a class of the specification")
        elif name in seen:
            model_coverage.append(f"{model_path.name}:{number}: '{name}' already named on line {seen[name]}")
        else:
            seen[name] = number
    model_coverage.extend(f"{name}  (spec line {spec[name].line})" for name in sorted(spec_classes - set(seen)))

    spec_names = set(spec).union(*(section.attributes for section in spec.values()))
    for number, cell in read_taxonomy_fields(taxonomy_path):
        _, unknown = resolve_names(cell, spec_names)
        taxonomy_unknown.extend(f"{taxonomy_path.name}:{number}: '{token}'" for token in unknown)

    for name, uml_class in uml.items():
        where = f"{uml_class.file}:{uml_class.line}"
        if name not in inventory:
            no_inventory.append(f"{name}  ({where})")
        if name not in spec:
            no_heading.append(f"{name}  ({where})")
            continue
        section = spec[name]
        for attribute, where in uml_class.attributes.items():
            if attribute not in section.attributes:
                no_attribute.append(f"{name}.{attribute}  ({where})")
        types = [type_ for _, type_ in section.attributes.values()]
        for part, where in uml_class.parts:
            # Profiles hang off the root by structure; only value types need an attribute.
            if uml[part].value_type and not any(re.search(rf"\b{part}\b", type_) for type_ in types):
                no_attribute.append(f"{name}: no attribute of type {part}  ({where})")

    # Simple value types such as Duration are only used as attribute types, not drawn as classes.
    simple_types = set().union(*(uml_class.attribute_types for uml_class in uml.values()))

    for name in inventory:
        if name not in spec and name not in uml:
            not_in_uml.append(f"{name}  (class inventory, line {inventory[name]})")

    for name, section in spec.items():
        if not section.attributes:
            continue
        known = set(section.attributes)
        sourced: set[str] = set()
        for number, cell in section.source_cells:
            names, unknown = resolve_names(cell, known)
            sourced |= names
            unknown_names.extend(f"line {number}: {name} has no attribute '{token}'" for token in unknown)
        for number, text in section.source_comments:
            for token in filter(None, (part.strip() for part in text.split(","))):
                if token in known:
                    sourced.add(token)
                else:
                    unknown_names.append(f"line {number}: {name} has no attribute '{token}'")
        hint = ""
        if len(section.source_paragraphs) > len(section.source_comments):
            lines = ", ".join(map(str, section.source_paragraphs))
            hint = f"; check the Source paragraph, line {lines}"
        for attribute, (number, _) in section.attributes.items():
            if attribute not in sourced:
                no_source.append(f"{name}.{attribute}  (line {number}{hint})")

        if name not in uml:
            if name not in simple_types:
                not_in_uml.append(f"{name}  (line {section.line})")
            continue
        parts = [part for part, _ in uml[name].parts]
        for attribute, (number, type_) in section.attributes.items():
            drawn = any(re.search(rf"\b{part}\b", type_) for part in parts)
            if attribute not in uml[name].attributes and not drawn:
                not_in_uml.append(f"{name}.{attribute}  (line {number})")
    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--spec", type=Path, default=ANNEX / "SAR-technical-specification.md")
    parser.add_argument("--uml", type=Path, default=ANNEX / "uml")
    parser.add_argument("--taxonomy", type=Path, default=ANNEX / "EO-Attribute-Taxonomy-Baseline.md")
    parser.add_argument("--model", type=Path, default=ANNEX / "SAR-data-model.md")
    args = parser.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    try:
        uml = read_uml(args.uml)
        if not uml:
            print(f"No UML classes found in {args.uml}", file=sys.stderr)
            return 2
        findings = check(uml, args.spec, args.taxonomy, args.model)
    except OSError as error:
        print(error, file=sys.stderr)
        return 2

    attributes = sum(len(uml_class.attributes) for uml_class in uml.values())
    print(f"UML model: {len(uml)} classes, {attributes} attributes")
    print(f"Specification: {args.spec.name}")
    for title, items in findings.items():
        print(f"\n{title}: {len(items)}")
        for item in items:
            print(f"  - {item}")
    return 1 if any(findings.values()) else 0


if __name__ == "__main__":
    sys.exit(main())
