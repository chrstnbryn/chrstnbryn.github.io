"""Render the static project archive from projects.json."""

from html import escape
import json
from pathlib import Path


ROOT = Path(__file__).parent
PROJECTS = json.loads((ROOT / "projects.json").read_text(encoding="utf-8"))
INDEX = ROOT / "index.html"
BEGIN = "<!-- archive:begin -->"
END = "<!-- archive:end -->"


def render(project: dict[str, object]) -> str:
    title = escape(str(project["title"]))
    summary = escape(str(project["summary"]))
    repositories = project["repositories"]
    assert isinstance(repositories, list) and repositories
    repository_count = len(repositories)
    noun = "repository" if repository_count == 1 else "repositories"
    names = "\n".join(
        f"                  <li><code>{escape(str(name))}</code></li>"
        for name in repositories
    )
    return f"""            <article class="archive-card">
              <span class="archive-private">Private source</span>
              <h3>{title}</h3>
              <p>{summary}</p>
              <details><summary>{repository_count} {noun}</summary><ul>
{names}
              </ul></details>
            </article>"""


def main() -> None:
    names = [name for project in PROJECTS for name in project["repositories"]]
    if len(names) != len(set(names)):
        raise ValueError("A repository appears in more than one project")
    source = INDEX.read_text(encoding="utf-8")
    if source.count(BEGIN) != 1 or source.count(END) != 1:
        raise ValueError("Archive markers are missing or repeated")
    content = "\n".join(render(project) for project in PROJECTS)
    before, rest = source.split(BEGIN, 1)
    _, after = rest.split(END, 1)
    INDEX.write_text(f"{before}{BEGIN}\n{content}\n            {END}{after}", encoding="utf-8")
    print(f"Rendered {len(PROJECTS)} projects from {len(names)} repositories")


if __name__ == "__main__":
    main()
