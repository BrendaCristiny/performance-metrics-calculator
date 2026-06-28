def formatar(segundos: float) -> str:
    """Converte segundos para HH:MM:SS."""
    h = int(segundos // 3600)
    m = int((segundos % 3600) // 60)
    s = int(segundos % 60)
    return f"{h:02d}:{m:02d}:{s:02d}"


def converter_para_segundos(entrada: str) -> int:
    """
    Aceita:
    MM:SS
    HH:MM:SS
    Minutos decimais
    """

    if ":" in entrada:

        partes = entrada.split(":")

        if len(partes) == 2:
            minutos, segundos = map(int, partes)

            if segundos >= 60:
                raise ValueError

            return minutos * 60 + segundos

        elif len(partes) == 3:
            horas, minutos, segundos = map(int, partes)

            if minutos >= 60 or segundos >= 60:
                raise ValueError

            return horas * 3600 + minutos * 60 + segundos

        raise ValueError

    return int(float(entrada) * 60)


def media_tradicional():

    print("\n--- MÉDIA TRADICIONAL (CSAT / NOTAS) ---")
    print("Digite notas entre 0 e 100.")
    print("Digite 'FIM' para calcular.\n")

    notas = []

    while True:

        entrada = input("Nota: ").strip()

        if entrada.upper() == "FIM":
            break

        try:

            nota = float(entrada)

            if nota < 0 or nota > 100:
                print("A nota deve estar entre 0 e 100.")
                continue

            notas.append(nota)

        except ValueError:
            print("Entrada inválida. Digite uma nota ou 'FIM'.")

    if not notas:
        print("\nNenhuma nota informada.")
        return

    media = sum(notas) / len(notas)

    print("\n" + "=" * 40)
    print("RELATÓRIO")
    print("=" * 40)
    print(f"Quantidade de notas: {len(notas)}")
    print(f"Maior nota: {max(notas):.2f}")
    print(f"Menor nota: {min(notas):.2f}")
    print(f"Média final: {media:.2f}")
    print("=" * 40)


def media_aht():

    META_AHT_MINUTOS = 13
    META_AHT_SEGUNDOS = META_AHT_MINUTOS * 60

    duracoes = []

    print("\n--- MÉDIA DE TEMPO (AHT) ---")
    print(f"Meta configurada: {META_AHT_MINUTOS}:00\n")

    print("Formatos aceitos:")
    print("  MM:SS      Ex.: 05:30")
    print("  HH:MM:SS   Ex.: 01:05:30")
    print("  Minutos    Ex.: 12.5")
    print("Digite 'FIM' para calcular.\n")

    while True:

        entrada = input("Tempo: ").strip()

        if entrada.upper() == "FIM":
            break

        try:

            duracoes.append(converter_para_segundos(entrada))

        except ValueError:
            print("Formato inválido.")

    if not duracoes:
        print("\nNenhuma chamada registrada.")
        return

    soma = sum(duracoes)
    media = soma / len(duracoes)

    print("\n" + "=" * 40)
    print("RELATÓRIO DE PRODUTIVIDADE")
    print("=" * 40)

    print(f"Total de chamadas: {len(duracoes)}")
    print(f"Tempo total: {formatar(soma)}")
    print(f"Média AHT: {formatar(media)}")
    print(f"Meta: {formatar(META_AHT_SEGUNDOS)}")

    print("-" * 40)

    if media <= META_AHT_SEGUNDOS:

        diferenca = META_AHT_SEGUNDOS - media

        print("STATUS: DENTRO DA META")
        print(f"Resultado: {formatar(diferenca)} abaixo da meta.")

    else:

        diferenca = media - META_AHT_SEGUNDOS

        print("STATUS: FORA DA META")
        print(f"Necessário reduzir {formatar(diferenca)} por chamada.")

    print("=" * 40)


def menu():

    while True:

        print("\n" + "=" * 45)
        print("PERFORMANCE METRICS CALCULATOR")
        print("=" * 45)
        print("1 - Média Tradicional (CSAT / Notas)")
        print("2 - Média de Tempo (AHT)")
        print("0 - Sair")

        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "1":
            media_tradicional()

        elif opcao == "2":
            media_aht()

        elif opcao == "0":
            print("\nPrograma encerrado.")
            break

        else:
            print("\nOpção inválida.")


menu()
