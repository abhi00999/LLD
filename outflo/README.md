
create a table users:

we have db 
db = myDatabase()

db.insertRow({pravesh, test, })

1. add_user
2. get_user
3. get_all_users

def add_user(self, )

class UserDB:
		def __init__(self, name: str, schema: Dict[str, Dict[str,Any]]):
    	"""
      schema format:
      {
      	'username': "pravesh", 
        'password' : "test", 
        'age' : 24, 
        'based' : "Bangalore" 
      }
      unique: list of field name that must be unique
      """
      self.name = name
      self.schema = schema
      ...
      
      def _validate():
      	...
      
      def _apply_unique(doc):
      	...
      
      def create(self, doc: Dict[str, Any])
      	self._validate(doc)
        self._apply_unique(doc)
        _id = next(self._id_seq)
        now = int(time.time())
        row = {"id": _id, "created_at": now, "updated_at": now, **doc}
        self._rows[_id] = row

        for f in self.unique:
        # f is field name like username, password, age, based
            if f in doc and doc[f] is not None:
                self._unique_id[f][doc[f]] = _id
        return row
      
      def read(self, _id: int) -> Dict[str, Any]:
        row = self._rows.get(_id)

        if not row:
            raise NotFoundError("")
        
        return dict(row)
    
      def read_by_column(self, value: str):
        -> run a for loop with given values and return

      def read_all():
        ...
    
      def update(self, _id: int, patch: Dict[str, Any]) -> Dict[str , Any]:

      def delete():



1. Create

validate -> O(m) -> m = number of fields(small and constant)
assign id > O(1)
inserting into main dict -> O(1)
inserting into unique dicts -> O(k) -> k = no. of unique field

O(1)

2. Read
Lookup by ID -> O(1)
returning a copy of the row -> constant

Overall -> O(1)

3. Update
Lookup by ID -> O(1)
schema validation 

4. Read by column:
will be running a for loop -> O(no. of rows)

better approach -> if we implement indexing here-> O(1)

5. Delete: 
Lookup -> O(1)







        
