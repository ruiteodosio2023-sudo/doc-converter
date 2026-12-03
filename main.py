import argparse
import sys
from converter import converter_arquivo


def main():
    parser = argparse.ArgumentParser(
        description="Conversor de ficheiros entre PDF, DOCX e TXT."
    )
    parser.add_argument("arquivo", help="Caminho do ficheiro de origem")
    parser.add_argument(
        "-f",
        "--formato",
        required=True,
        choices=["txt", "docx"],
        help="Formato de saída desejado (txt ou docx)",
    )

    args = parser.parse_args()

    try:
        saida = converter_arquivo(args.arquivo, args.formato)
        print(f"[OK] Ficheiro convertido com sucesso: {saida}")
    except Exception as erro:
        print(f"[ERRO] Falha na conversão: {erro}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
