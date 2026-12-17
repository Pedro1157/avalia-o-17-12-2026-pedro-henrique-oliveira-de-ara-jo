def validar_grupo(texto):
    """Recebe texto. Devolve (tamanho, None) ou (None, mensagem)."""
    texto = texto.strip()
    if not texto:
        return None, "Informe o tamanho do grupo."

    try:
        tamanho = int(texto)
    except ValueError:
        return None, "O tamanho do grupo deve ser um número inteiro."

    if not 1 <= tamanho <= 8:
        return None, "O tamanho do grupo deve estar entre 1 e 8 pessoas."

    return tamanho, None


def filtrar_oficinas(oficinas, tamanho):
    """Recebe uma lista e um inteiro válido. Devolve uma lista de oficinas."""
    return [
        oficina
        for oficina in oficinas
        if oficina["aberta"] is True and oficina["vagas"] >= tamanho
    ]



#
