import json
import os

VALOR_DIARIA = 250


def extrair_informacoes(mensagem, tipo):
    msg = mensagem.lower()

    if tipo == "reserva":
        categoria = "reserva"
        numero_diarias = 1
        if "3 dias" in msg or "três dias" in msg:
            numero_diarias = 3
        elif "5 dias" in msg or "cinco dias" in msg:
            numero_diarias = 5
        elif "semana" in msg:
            numero_diarias = 7
    else:
        categoria = tipo
        numero_diarias = 0

    return categoria, numero_diarias


def processar_solicitacao(solicitacao):
    mensagem = solicitacao["mensagem"]
    tipo = solicitacao["tipo"]

    categoria, numero_diarias = extrair_informacoes(mensagem, tipo)

    valor_total = numero_diarias * VALOR_DIARIA if categoria == "reserva" else None
    prioritario = solicitacao.get("urgencia") == "alta"

    return {
        "id": solicitacao["id"],
        "cliente": solicitacao["cliente"],
        "categoria": categoria,
        "urgencia": solicitacao.get("urgencia", "baixa"),
        "numero_diarias": numero_diarias,
        "valor_total": valor_total,
        "prioritario": prioritario,
        "mensagem": mensagem,
    }


def main():
    caminho = os.path.join(os.path.dirname(__file__), "solicitacoes.json")

    with open(caminho, encoding="utf-8") as f:
        solicitacoes = json.load(f)

    processadas = [processar_solicitacao(s) for s in solicitacoes]
    processadas.sort(key=lambda s: s["prioritario"], reverse=True)

    with open("relatorio_processado.json", "w", encoding="utf-8") as f:
        json.dump(processadas, f, ensure_ascii=False, indent=2)

    print(f"Processadas {len(processadas)} solicitações e salvas em relatorio_processado.json")


if __name__ == "__main__":
    main()
