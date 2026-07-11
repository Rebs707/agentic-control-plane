class BaseService:

    def create(self, obj):
        raise NotImplementedError

    def list(self):
        raise NotImplementedError

    def get(self, obj_id):
        raise NotImplementedError

    def delete(self, obj_id):
        raise NotImplementedError
