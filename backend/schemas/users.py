from pydantic import BaseModel, ConfigDict, Field, EmailStr


class UserSchema(BaseModel):
    username: str = Field(..., min_length=1, max_length=21, description="Имя пользователя")
    email: EmailStr = Field(..., description="Почта")
    
      
      
class UserCreate(UserSchema):
    password: str = Field(..., min_length=8, max_length=100, description="Пароль" )  

class UserResponse(UserSchema):
    model_config = ConfigDict(from_attributes=True)
    id: int