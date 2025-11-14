class FamilyStructure:

    def __init__(self, last_name):
        self.last_name = last_name
        self._next_id = 1
        self._members = []

    # Este método genera un 'id' único al agregar miembros (NO modificar)
    def _generate_id(self):
        generated_id = self._next_id
        self._next_id += 1
        return generated_id

    def add_member(self, member):
        # Si no trae ID, se genera
        if "id" not in member or member["id"] is None:
            member["id"] = self._generate_id()

        # Forzar el apellido a ser siempre Jackson
        member["last_name"] = self.last_name

        self._members.append(member)
        return member

    def delete_member(self, id):
        for index, m in enumerate(self._members):
            if m["id"] == id:
                self._members.pop(index)
                return True
        return False

    def get_member(self, id):
        for m in self._members:
            if m["id"] == id:
                return m
        return None

    def get_all_members(self):
        return self._members
