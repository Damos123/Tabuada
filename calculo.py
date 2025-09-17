linha = 1
coluna = 1
while linha <= 10:
    while coluna <= 10:
        print(f"{linha} x {coluna} = {linha * coluna}")
        function = linha * coluna
        coluna += 1
    linha += 1
    coluna = 1
    print()

