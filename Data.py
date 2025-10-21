class Data:
    def __init__(self, dia: int, mes: int, ano: int):
        if not self.__data_valida(dia, mes, ano):
            raise ValueError(f"Data inválida: {dia:02d}/{mes:02d}/{ano}")
        self.dia = dia
        self.mes = mes
        self.ano = ano

    def __data_valida(self, dia, mes, ano):
        if mes < 1 or mes > 12:
            return False

        dias_no_mes = [31, 28, 31, 30, 31, 30, 31,
                       31, 30, 31, 30, 31]

        if self.__ano_bissexto(ano):
            dias_no_mes[1] = 29

        if dia < 1 or dia > dias_no_mes[mes - 1]:
            return False

        return True

    def __ano_bissexto(self, ano):
        return (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0)

    def __str__(self):
        return f"{self.dia:02d}/{self.mes:02d}/{self.ano}"


# ---------- TESTES ----------
def testar_data(dia, mes, ano):
    try:
        data = Data(dia, mes, ano)
        print("Data válida:", data)
    except ValueError as e:
        print("Erro:", e)


#TESTES
testar_data(15, 10, 2025) 
testar_data(29, 2, 2024)  
testar_data(31, 3, 2025)  
testar_data(30, 2, 2025) 
testar_data(31, 4, 2025)  
testar_data(-1, 1, 2025)