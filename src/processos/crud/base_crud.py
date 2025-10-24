class BaseCRUD:
    """
    Classe base para operações CRUD (Create, Read, Update, Delete).

    Métodos:
    - create: Cria um novo registro.
    - read: Lê um registro existente.
    - update: Atualiza um registro existente.
    - delete: Deleta um registro existente.
    """

    def create(self, data):
        """
        Cria um novo registro.

        :param data: Dados a serem salvos.
        """
        raise NotImplementedError("Método 'create' não implementado.")

    def read(self, record_id):
        """
        Lê um registro existente.

        :param record_id: ID do registro a ser lido.
        :return: Dados do registro.
        """
        raise NotImplementedError("Método 'read' não implementado.")

    def update(self, record_id, data):
        """
        Atualiza um registro existente.

        :param record_id: ID do registro a ser atualizado.
        :param data: Novos dados a serem salvos.
        """
        raise NotImplementedError("Método 'update' não implementado.")

    def delete(self, record_id):
        """
        Deleta um registro existente.

        :param record_id: ID do registro a ser deletado.
        """
        raise NotImplementedError("Método 'delete' não implementado.")