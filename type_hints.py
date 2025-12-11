from dataclasses import dataclass
from typing import Optional,List,Dict

@dataclass
class User:
    id : int
    name : str
    active:bool=True

def get_user_status(user_id:int,user_data:Dict[int,User])->Optional[str]:
    user=user_data.get(user_id)
    if user is None:
        return None
    
    if user.active:
        return "Active"
    else:
        return "Inactive"
    
def main()->None:
    users:Dict[int,User]={
        101:User(id=101,name="hello",active=True),
        102:User(id=102,name='world',active=False),
        103:User(id=103,name="Tom",active=True)
    }
    status_hello=get_user_status(101,users)
    print("hello's status:",status_hello)

    status_worlds=get_user_status(102,users)
    print("worlds's status:",status_worlds)

    status_Tom=get_user_status(103,users)
    print("Tom's status",status_Tom)

    status_abc=get_user_status(111,users)
    print("abc's status",status_abc)

    user_list:List[User]=list(users.values())
    print("Total user in List:",len(user_list))

if __name__=="__main__":
        main()



