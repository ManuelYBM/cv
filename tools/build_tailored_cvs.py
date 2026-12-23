from __future__ import annotations

import re
import textwrap
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "applications"


@dataclass(frozen=True)
class Variant:
    language: str
    summary: str
    experience: tuple[str, str]
    project: tuple[str, str]
    skills: tuple[str, str, str]
    project_first: bool = False
    project_stack: str = "Python, FastAPI, ChromaDB, Gemini"


def wrapped(text: str, indent: int, width: int = 88) -> str:
    prefix = " " * indent
    return "\n".join(
        prefix + line
        for line in textwrap.wrap(
            text,
            width=max(20, width - indent),
            break_long_words=False,
            break_on_hyphens=False,
        )
    )


def replace_section(source: str, name: str, body: str) -> str:
    pattern = rf"\\section\{{{re.escape(name)}\}}\s*.*?(?=\n\\section\{{|\n\\end\{{document\}})"
    replacement = f"\\section{{{name}}}\n\n{body.rstrip()}\n"
    updated, count = re.subn(pattern, lambda _: replacement, source, flags=re.DOTALL)
    if count != 1:
        raise RuntimeError(f"Expected one section named {name!r}, found {count}")
    return updated


def move_before(source: str, moving: str, anchor: str) -> str:
    pattern = rf"(\\section\{{{re.escape(moving)}\}}\s*.*?)(?=\n\\section\{{|\n\\end\{{document\}})"
    match = re.search(pattern, source, flags=re.DOTALL)
    if not match:
        raise RuntimeError(f"Could not find section {moving!r}")
    block = match.group(1).rstrip() + "\n\n"
    source = source[: match.start()] + source[match.end() :]
    marker = rf"\section{{{anchor}}}"
    index = source.find(marker)
    if index < 0:
        raise RuntimeError(f"Could not find anchor section {anchor!r}")
    return source[:index] + block + source[index:]


def summary_body(text: str, language: str) -> str:
    topsep = "2pt" if language == "en" else "1pt"
    return rf"""\begin{{itemize}}[
  leftmargin=0.15in,
  label={{}},
  topsep={topsep},
  itemsep=0pt,
  parsep=0pt,
  partopsep=0pt
]
  \small{{
    \item{{
{wrapped(text, 6)}
    }}
  }}
\end{{itemize}}"""


def experience_body(bullets: tuple[str, str], language: str) -> str:
    if language == "en":
        role = "Software Engineering Intern"
        date = "August 2025 -- Present"
        location = "Mérida, Yucatán, Mexico"
    else:
        role = "Practicante de Ingeniería de Software"
        date = "Agosto de 2025 -- Actualidad"
        location = "Mérida, Yucatán, México"
    return rf"""\resumeSubHeadingListStart
  \resumeSubheading
    {{{role}}}
    {{{date}}}
    {{
      \href{{https://amigosxeldomino.com/}}
      {{\underline{{Amigos por el Dominó}}}}
    }}
    {{{location}}}

  \resumeItemListStart
    \resumeItem{{
{wrapped(bullets[0], 6)}
    }}

    \resumeItem{{
{wrapped(bullets[1], 6)}
    }}
  \resumeItemListEnd
\resumeSubHeadingListEnd"""


def project_body(bullets: tuple[str, str], stack: str, language: str) -> str:
    title = "Astro AI -- RAG Assistant" if language == "en" else "Astro AI -- Asistente RAG"
    date = "Nov. 2026 -- Present" if language == "en" else "Nov. de 2026 -- Actualidad"
    return rf"""\resumeSubHeadingListStart
  \resumeProjectHeading
    {{
      \href{{https://github.com/ManuelYBM/astro-ai-rag}}
      {{\textbf{{\underline{{{title}}}}}}}
      $|$ \emph{{{stack}}}
    }}
    {{{date}}}

  \resumeItemListStart
    \resumeItem{{
{wrapped(bullets[0], 6)}
    }}

    \resumeItem{{
{wrapped(bullets[1], 6)}
    }}
  \resumeItemListEnd
\resumeSubHeadingListEnd"""


def skills_body(lines: tuple[str, str, str], language: str) -> str:
    labels = (
        ("Programming Languages", r"Backend \& Frameworks", r"Databases \& Tools")
        if language == "en"
        else ("Lenguajes de programación", "Backend y frameworks", "Bases de datos y herramientas")
    )
    topsep = "2pt" if language == "en" else "1pt"
    return rf"""\begin{{itemize}}[
  leftmargin=0.15in,
  label={{}},
  topsep={topsep},
  itemsep=0pt,
  parsep=0pt,
  partopsep=0pt
]
  \small{{
    \item{{
      \textbf{{{labels[0]}}}{{: {lines[0]}}} \\[1pt]

      \textbf{{{labels[1]}}}{{: {lines[1]}}} \\[1pt]

      \textbf{{{labels[2]}}}{{: {lines[2]}}}
    }}
  }}
\end{{itemize}}"""


AI_PROJECT_EN = (
    "Built an end-to-end RAG assistant over 59 retrieval-eligible documents, generating 120 Google AI embeddings in ChromaDB and source-grounded Spanish answers with validated citations.",
    "Implemented FastAPI ingestion and query endpoints, TXT/Markdown/PDF uploads, persistent vector search, low-relevance abstention, a Streamlit client, and 39 automated tests.",
)

AI_PROJECT_ES = (
    "Construí un asistente RAG de extremo a extremo sobre 59 documentos recuperables, generando 120 embeddings de Google AI en ChromaDB y respuestas en español respaldadas por citas validadas.",
    "Implementé endpoints de ingesta y consulta con FastAPI, carga de TXT/Markdown/PDF, búsqueda vectorial persistente, abstención ante baja relevancia, una interfaz Streamlit y 39 pruebas automáticas.",
)

BACKEND_EXPERIENCE_EN = (
    "Develop TypeScript services and React/HTML interfaces for a production tournament platform, shipping event-capacity workflows, replay persistence and filtering, and migration-safe automated tests across MySQL and Redis.",
    "Hardened PayPal checkout for approximately 250 paying members by validating orders and blocking reused IDs; added reusable JWT authorization and account-level access controls with automated tests.",
)

BACKEND_EXPERIENCE_ES = (
    "Desarrollo servicios TypeScript e interfaces React/HTML para una plataforma de torneos en producción, incluyendo flujos de capacidad, persistencia y filtrado de repeticiones, y pruebas seguras ante migraciones sobre MySQL y Redis.",
    "Reforcé PayPal Checkout para aproximadamente 250 miembros mediante validación de órdenes y bloqueo de identificadores reutilizados; añadí autorización JWT y controles de acceso por cuenta con pruebas automáticas.",
)


VARIANTS: dict[str, Variant] = {
    "cv_resolv_junior_ai_ml": Variant(
        language="en",
        summary="AI/ML-focused Computer Science student and ICPC World Finalist with an end-to-end RAG system in Python, FastAPI, Gemini, and ChromaDB, plus production backend experience integrating payments, authentication, MySQL, and Redis. Comfortable turning ambiguous requirements into tested APIs and traceable data workflows.",
        experience=(
            "Build and test production TypeScript services that integrate PayPal and persist tournament workflows across MySQL and Redis, including replay filtering and migration-safe data changes.",
            "Implemented order validation, duplicate-payment prevention, reusable JWT authorization, and account-level access controls for approximately 250 paying members.",
        ),
        project=AI_PROJECT_EN,
        skills=(
            "Python, TypeScript, JavaScript, SQL, Java, C++",
            "FastAPI, REST APIs, Node.js, Express, Pydantic, Streamlit, Prisma ORM",
            "RAG, Gemini, embeddings, ChromaDB, MySQL, PostgreSQL, Redis, Docker, Git, Linux, JWT, CI/CD",
        ),
        project_first=True,
    ),
    "cv_amazon_sde_intern": Variant(
        language="en",
        summary="Computer Science student and ICPC World Finalist with strong data structures, algorithms, and problem-solving foundations, plus production software engineering experience. Build tested backend and AI applications in C++, Java, Python, TypeScript, and SQL with attention to correctness, ownership, and maintainability.",
        experience=BACKEND_EXPERIENCE_EN,
        project=(
            "Designed a modular Python RAG application with FastAPI, Gemini, and ChromaDB, indexing 59 eligible documents and returning evidence-grounded answers with validated citations.",
            "Built reproducible ingestion, persistent retrieval, file uploads, failure-aware abstention, and 39 automated tests covering API, retrieval, and UI behavior.",
        ),
        skills=(
            "C++, Java, Python, TypeScript, JavaScript, SQL, C",
            "Data Structures, Algorithms, OOP, FastAPI, Node.js, Express, REST APIs, Spring Boot",
            "MySQL, PostgreSQL, Redis, ChromaDB, Git, Linux, Docker, CI/CD, JWT",
        ),
    ),
    "cv_c3ai_software_engineer_intern": Variant(
        language="en",
        summary="Computer Science student and ICPC World Finalist who builds production web services and end-to-end AI applications. Experienced with JavaScript/TypeScript, Python, Java, object-oriented design, REST APIs, automated testing, and debugging across frontend, backend, and data layers.",
        experience=BACKEND_EXPERIENCE_EN,
        project=AI_PROJECT_EN,
        skills=(
            "JavaScript, TypeScript, Java, Python, C++, SQL, HTML/CSS",
            "OOP, React, Node.js, Express, FastAPI, REST APIs, Spring Boot, Streamlit",
            "MySQL, Redis, PostgreSQL, ChromaDB, Gemini, RAG, Git, Linux, Docker, CI/CD",
        ),
        project_first=True,
    ),
    "cv_c3ai_qa_engineer_intern": Variant(
        language="en",
        summary="Computer Science student and ICPC World Finalist with production test automation, strong debugging skills, and experience validating APIs, databases, and AI workflows. Build maintainable tests in Python and TypeScript, reproduce failures across system layers, and document behavior with clear technical evidence.",
        experience=(
            "Develop TypeScript services and migration-safe automated tests for production workflows backed by MySQL and Redis, covering persistence, filtering, and event-capacity behavior.",
            "Tested and hardened PayPal and JWT flows for approximately 250 members, validating orders, preventing duplicate IDs, and enforcing account-level authorization.",
        ),
        project=(
            "Built a modular Python/FastAPI RAG system integrating Gemini and persistent ChromaDB retrieval across API, storage, embedding, and UI components.",
            "Created 39 automated tests for API validation, vector persistence, retrieval, citation rules, uploads, low-relevance abstention, and Streamlit behavior.",
        ),
        skills=(
            "JavaScript, TypeScript, Java, Python, C++, SQL",
            "Test Automation, Pytest, OOP, FastAPI, REST APIs, Node.js, Express",
            "Git, Linux, MySQL, Redis, ChromaDB, Gemini, RAG, Docker, CI/CD, debugging",
        ),
        project_first=True,
    ),
    "cv_oracle_software_engineer_intern": Variant(
        language="en",
        summary="Computer Science student and ICPC World Finalist with production backend experience and an end-to-end generative AI project. Develop tested software in Java, Python, TypeScript, C++, and SQL, with experience across REST APIs, relational databases, authentication, vector search, and technical documentation.",
        experience=BACKEND_EXPERIENCE_EN,
        project=AI_PROJECT_EN,
        skills=(
            "Java, Python, TypeScript, JavaScript, C++, SQL, C",
            "Spring Boot, FastAPI, Node.js, Express, React, REST APIs, OOP, Prisma ORM",
            "MySQL, PostgreSQL, Redis, ChromaDB, Gemini, RAG, Git, Linux, Docker, CI/CD",
        ),
    ),
    "cv_salesforce_junior_automation_reliability": Variant(
        language="en",
        summary="Junior software engineer and ICPC World Finalist focused on automation, reliable APIs, and AI-assisted systems. Bring production experience hardening payments and access controls, plus a tested RAG service with retrieval safeguards, validated citations, and failure-aware behavior.",
        experience=(
            "Develop production TypeScript services and automated tests across MySQL and Redis, including replay persistence, filtering, capacity rules, and migration-safe data changes.",
            "Improved reliability and security for approximately 250 paying members through PayPal order validation, duplicate-payment prevention, reusable JWT authorization, and account-level access controls.",
        ),
        project=(
            "Built a Python/FastAPI RAG service with 120 Gemini embeddings, persistent ChromaDB retrieval, grounded generation, citation validation, and explicit abstention when evidence is insufficient.",
            "Added secure file constraints, reproducible ingestion, structured error handling, API/UI integration, and 39 automated tests covering expected behavior and failure cases.",
        ),
        skills=(
            "Python, TypeScript, JavaScript, Java, SQL, C++",
            "FastAPI, Node.js, Express, REST APIs, React, Spring Boot, automated testing",
            "RAG, Gemini, ChromaDB, MySQL, PostgreSQL, Redis, Git, Linux, Docker, JWT, CI/CD",
        ),
        project_first=True,
    ),
    "cv_ellucian_software_engineer_i": Variant(
        language="en",
        summary="Full-stack-oriented Computer Science student and ICPC World Finalist with production experience in TypeScript, React, Node.js, REST APIs, MySQL, and Redis. Also built a tested Python/FastAPI RAG application, combining pragmatic delivery with strong algorithms and debugging skills.",
        experience=BACKEND_EXPERIENCE_EN,
        project=AI_PROJECT_EN,
        skills=(
            "JavaScript, TypeScript, Python, Java, SQL, C++, HTML/CSS",
            "React, Node.js, Express, FastAPI, REST APIs, Spring Boot, Prisma ORM, Socket.IO",
            "MySQL, PostgreSQL, Redis, ChromaDB, Git, Docker, Linux, CI/CD, JWT, RAG",
        ),
    ),
    "cv_ellucian_software_engineer_i_ai_api": Variant(
        language="en",
        summary="Entry-level software engineer and ICPC World Finalist with production experience building secure TypeScript APIs and web workflows, plus a complete Python/FastAPI generative AI application. Work across backend services, React interfaces, data integrations, authentication, automated tests, and technical documentation.",
        experience=(
            "Develop TypeScript services and React/HTML interfaces for a production platform, shipping REST-backed workflows, MySQL/Redis persistence, filtering, and migration-safe automated tests.",
            "Integrated PayPal and reusable JWT authorization for approximately 250 members, validating external API data, preventing duplicate payments, and enforcing account-level access controls.",
        ),
        project=AI_PROJECT_EN,
        skills=(
            "TypeScript, JavaScript, Python, Java, SQL, C++, HTML/CSS",
            "REST APIs, FastAPI, React, Node.js, Express, Spring Boot, Prisma ORM, Streamlit",
            "Gemini, RAG, ChromaDB, MySQL, PostgreSQL, Redis, Git, Docker, Linux, JWT, CI/CD",
        ),
        project_first=True,
    ),
    "cv_ibm_qa_automation_intern": Variant(
        language="en",
        summary="Computer Science student and ICPC World Finalist with strong debugging and analytical skills, production backend experience, and hands-on test automation in Python and TypeScript. Comfortable with Linux, Git, APIs, databases, reproducible workflows, and isolating failures across system components.",
        experience=(
            "Develop TypeScript services and migration-safe automated tests for MySQL- and Redis-backed tournament workflows, covering persistence, filtering, and event-capacity behavior.",
            "Tested and hardened PayPal and JWT flows for approximately 250 paying members, validating orders, preventing duplicate IDs, and enforcing account-level authorization.",
        ),
        project=(
            "Built and debugged a Python/FastAPI RAG system integrating Gemini and persistent ChromaDB retrieval across API, storage, embedding, and UI components.",
            "Created 39 automated tests for API validation, real vector-store persistence with synthetic embeddings, retrieval, citation rules, uploads, and Streamlit behavior.",
        ),
        skills=(
            "Python, TypeScript, JavaScript, C++, Java, SQL, C",
            "Automated Testing, FastAPI, REST APIs, Node.js, Express, Pytest, OOP",
            "Linux, Git, MySQL, Redis, PostgreSQL, ChromaDB, Docker, CI/CD, debugging",
        ),
    ),
    "cv_toshiba_qa_automation_intern": Variant(
        language="en",
        summary="Computer Science student and ICPC World Finalist with hands-on Python and TypeScript test automation, Linux/Git workflows, and production backend experience. Strong at debugging, reproducing failures, validating APIs and persistence, and documenting system behavior.",
        experience=(
            "Develop TypeScript services and migration-safe automated tests for production workflows backed by MySQL and Redis, including replay persistence, filtering, and capacity rules.",
            "Validated and hardened PayPal checkout and JWT authorization for approximately 250 members, preventing duplicate order IDs and enforcing account-level access.",
        ),
        project=(
            "Built a modular Python/FastAPI RAG service with Gemini and persistent ChromaDB retrieval, tracing data from document ingestion through cited answers.",
            "Implemented 39 automated tests for API behavior, vector persistence, retrieval, uploads, citation validation, abstention, and Streamlit integration.",
        ),
        skills=(
            "Python, TypeScript, JavaScript, C++, Java, SQL, C",
            "Test Automation, Pytest, FastAPI, REST APIs, Node.js, Express, OOP",
            "Linux, Git, MySQL, Redis, ChromaDB, Docker, CI/CD, debugging, JWT",
        ),
    ),
    "cv_toshiba_devops_internship": Variant(
        language="en",
        summary="Computer Science student and ICPC World Finalist with experience building and testing backend services, automating reproducible workflows, and working with Linux, Git, Docker, databases, and CI/CD concepts. Comfortable debugging systems across application, API, and persistence layers.",
        experience=(
            "Develop and test TypeScript services across MySQL and Redis, delivering migration-safe persistence changes, filtering workflows, and production fixes for a tournament platform.",
            "Hardened PayPal and JWT integrations for approximately 250 members through order validation, duplicate prevention, reusable authorization, and automated regression tests.",
        ),
        project=(
            "Built a reproducible Python/FastAPI RAG system with environment-based configuration, persistent ChromaDB storage, Gemini integrations, and documented setup workflows.",
            "Added structured error handling and 39 automated tests spanning API, retrieval, vector persistence, file ingestion, and UI integration.",
        ),
        skills=(
            "Python, TypeScript, JavaScript, SQL, C++, Java, C",
            "FastAPI, Node.js, Express, REST APIs, automated testing, OOP",
            "Linux, Git, Docker, CI/CD, MySQL, Redis, PostgreSQL, ChromaDB, debugging",
        ),
    ),
    "cv_canonical_python_cloud": Variant(
        language="en",
        summary="Computer Science student and ICPC World Finalist focused on Python backend development, Linux workflows, APIs, and reliable data systems. Built a complete FastAPI RAG service with persistent vector storage and automated tests, alongside production experience with distributed application data in MySQL and Redis.",
        experience=BACKEND_EXPERIENCE_EN,
        project=(
            "Built a modular Python/FastAPI service integrating Gemini embeddings and generation with persistent ChromaDB retrieval across 59 eligible documents.",
            "Implemented configuration validation, reproducible ingestion, structured errors, file uploads, persistent indexing, a Streamlit HTTP client, and 39 automated tests.",
        ),
        skills=(
            "Python, TypeScript, JavaScript, SQL, C++, Java, C",
            "FastAPI, REST APIs, Node.js, Express, Pydantic, Streamlit, automated testing",
            "Linux, Git, Docker, CI/CD, MySQL, PostgreSQL, Redis, ChromaDB, Gemini, RAG",
        ),
        project_first=True,
    ),
    "cv_camtom_open_application": Variant(
        language="es",
        summary="Estudiante de Ciencias de la Computación y Finalista Mundial de ICPC con experiencia construyendo productos completos: servicios TypeScript/Node.js e interfaces React en producción, además de un asistente RAG en Python/FastAPI. Me interesa resolver problemas de producto con APIs claras, datos confiables y entregas comprobables.",
        experience=BACKEND_EXPERIENCE_ES,
        project=AI_PROJECT_ES,
        skills=(
            "TypeScript, JavaScript, Python, Java, SQL, C++, HTML/CSS",
            "React, Node.js, Express, FastAPI, APIs REST, Spring Boot, Prisma ORM",
            "MySQL, PostgreSQL, Redis, ChromaDB, Gemini, RAG, Git, Docker, Linux, JWT, CI/CD",
        ),
        project_first=True,
    ),
    "cv_danil_software_ai_intern": Variant(
        language="es",
        summary="Estudiante de Ciencias de la Computación y Finalista Mundial de ICPC con pensamiento lógico-algorítmico, experiencia backend en producción y formación en agentes de IA. Construí un sistema RAG completo en Python/FastAPI y disfruto descomponer problemas ambiguos, experimentar y validar soluciones con pruebas y evidencia.",
        experience=(
            "Desarrollo servicios TypeScript y flujos de datos sobre MySQL y Redis para una plataforma de torneos en producción, traduciendo reglas de negocio en implementaciones y pruebas automatizadas.",
            "Reforcé integraciones de PayPal y autorización JWT para aproximadamente 250 miembros mediante validación de órdenes, prevención de duplicados y controles de acceso por cuenta.",
        ),
        project=AI_PROJECT_ES,
        skills=(
            "Python, TypeScript, JavaScript, C++, Java, SQL",
            "FastAPI, Node.js, Express, APIs REST, Pydantic, Streamlit, React",
            "Agentes de IA, RAG, Gemini, embeddings, ChromaDB, MySQL, Redis, Git, Linux, Docker",
        ),
        project_first=True,
    ),
    "cv_linmex_backend_python_jr": Variant(
        language="es",
        summary="Desarrollador backend junior y estudiante de Ciencias de la Computación con experiencia en APIs y sistemas de datos en producción. Combino un servicio Python/FastAPI con carga de archivos, búsqueda persistente y pruebas automáticas, con experiencia profesional en autenticación, pagos, MySQL y Redis.",
        experience=(
            "Desarrollo y pruebo servicios TypeScript para flujos de torneos respaldados por MySQL y Redis, incluyendo persistencia, filtrado, reglas de capacidad y cambios seguros ante migraciones.",
            "Reforcé PayPal Checkout y autorización JWT para aproximadamente 250 miembros mediante validación de órdenes, prevención de identificadores duplicados y controles de acceso por cuenta.",
        ),
        project=(
            "Construí una API REST con Python/FastAPI para ingesta, búsqueda y consulta RAG, con carga controlada de TXT/Markdown/PDF y almacenamiento vectorial persistente en ChromaDB.",
            "Integré Gemini, configuración por entorno, errores estructurados, abstención ante baja relevancia y 39 pruebas automáticas de API, recuperación, persistencia e interfaz.",
        ),
        skills=(
            "Python, SQL, TypeScript, JavaScript, Java, C++",
            "FastAPI, APIs REST, Pydantic, Node.js, Express, Prisma ORM, autenticación JWT",
            "PostgreSQL, Redis, MySQL, ChromaDB, Linux, Docker, Git, CI/CD, Gemini, RAG",
        ),
        project_first=True,
    ),
    "cv_wayakna_fullstack_intern": Variant(
        language="es",
        summary="Estudiante de Ciencias de la Computación y Finalista Mundial de ICPC con experiencia full stack en TypeScript, React, Node.js y APIs REST, además de Python/FastAPI. He entregado funciones de producción respaldadas por MySQL y Redis y un proyecto de IA con arquitectura modular, persistencia y pruebas automatizadas.",
        experience=BACKEND_EXPERIENCE_ES,
        project=AI_PROJECT_ES,
        skills=(
            "TypeScript, JavaScript, Python, Java, SQL, C++, HTML/CSS",
            "React, Node.js, Express, FastAPI, APIs REST, Prisma ORM, Socket.IO",
            "MySQL, PostgreSQL, Redis, ChromaDB, Docker, Git, Linux, CI/CD, JWT, RAG",
        ),
    ),
}


def build(stem: str, variant: Variant) -> Path:
    source_name = "cv_en.tex" if variant.language == "en" else "cv_es.tex"
    source = (ROOT / source_name).read_text(encoding="utf-8")
    names = (
        ("Summary", "Experience", "Projects", "Technical Skills")
        if variant.language == "en"
        else ("Resumen profesional", "Experiencia", "Proyectos", "Habilidades técnicas")
    )
    source = replace_section(source, names[0], summary_body(variant.summary, variant.language))
    source = replace_section(source, names[1], experience_body(variant.experience, variant.language))
    source = replace_section(
        source,
        names[2],
        project_body(variant.project, variant.project_stack, variant.language),
    )
    source = replace_section(source, names[3], skills_body(variant.skills, variant.language))
    if variant.project_first:
        source = move_before(source, names[2], names[1])
    header = (
        f"% Tailored application version: {stem}\n"
        "% Generated by tools/build_tailored_cvs.py; edit the configuration, not this file.\n"
    )
    path = OUTPUT / f"{stem}.tex"
    path.write_text(header + source, encoding="utf-8", newline="\n")
    return path


def main() -> None:
    OUTPUT.mkdir(parents=True, exist_ok=True)
    for stem, variant in VARIANTS.items():
        path = build(stem, variant)
        print(path.relative_to(ROOT))


if __name__ == "__main__":
    main()
