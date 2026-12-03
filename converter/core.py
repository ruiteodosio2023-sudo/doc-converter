from pathlib import Path
from pypdf import PdfReader
from docx import Document


def ler_txt(caminho: Path) -> str:
    return caminho.read_text(encoding="utf-8")


def ler_docx(caminho: Path) -> str:
    doc = Document(caminho)
    return "\n".join(paragrafo.text for paragrafo in doc.paragraphs)


def ler_pdf(caminho: Path) -> str:
    leitor = PdfReader(caminho)
    paginas = [pagina.extract_text() or "" for pagina in leitor.pages]
    return "\n".join(paginas)


def salvar_txt(texto: str, destino: Path) -> None:
    destino.write_text(texto, encoding="utf-8")


def salvar_docx(texto: str, destino: Path) -> None:
    doc = Document()
    for linha in texto.splitlines():
        doc.add_paragraph(linha)
    doc.save(destino)


def converter_arquivo(origem_str: str, formato_destino: str) -> Path:
    origem = Path(origem_str)
    if not origem.exists():
        raise FileNotFoundError(f"Ficheiro não encontrado: {origem}")

    ext_origem = origem.suffix.lower()
    ext_destino = formato_destino.lower().lstrip(".")

    leitores = {
        ".txt": ler_txt,
        ".docx": ler_docx,
        ".pdf": ler_pdf,
    }

    escritores = {
        "txt": salvar_txt,
        "docx": salvar_docx,
    }

    if ext_origem not in leitores:
        raise ValueError(f"Formato de origem não suportado: {ext_origem}")

    if ext_destino not in escritores:
        raise ValueError(f"Formato de destino não suportado: .{ext_destino}")

    texto_extraido = leitores[ext_origem](origem)
    arquivo_saida = origem.with_suffix(f".{ext_destino}")
    escritores[ext_destino](texto_extraido, arquivo_saida)

    return arquivo_saida
