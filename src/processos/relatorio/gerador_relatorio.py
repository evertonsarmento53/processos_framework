class GeradorRelatorio:
    """
    Classe responsável por gerar relatórios a partir dos dados processados.

    Métodos:
        gerar_relatorio: Gera um relatório com base nos dados fornecidos.
        salvar_relatorio: Salva o relatório em um formato especificado.
    """

    def __init__(self, id_processo, dados):
        """
        Inicializa o gerador de relatórios.

        Parâmetros:
            id_processo (int): Identificador do processo.
            dados (dict): Dados a serem utilizados na geração do relatório.
        """
        self.id_processo = id_processo
        self.dados = dados

    def gerar_relatorio(self):
        """
        Gera um relatório com base nos dados fornecidos.

        Retorna:
            str: O conteúdo do relatório gerado.
        """
        # Implementação da lógica de geração do relatório
        relatorio = f"Relatório do Processo {self.id_processo}\n"
        relatorio += "Dados:\n"
        for chave, valor in self.dados.items():
            relatorio += f"{chave}: {valor}\n"
        return relatorio

    def salvar_relatorio(self, caminho):
        """
        Salva o relatório em um arquivo.

        Parâmetros:
            caminho (str): O caminho do arquivo onde o relatório será salvo.
        """
        relatorio = self.gerar_relatorio()
        with open(caminho, 'w') as arquivo:
            arquivo.write(relatorio)