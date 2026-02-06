from passlib.context import CryptContext
# Create password context
pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)
#for impleeemnting the hash we use the versio called the passlib[bcrypt]==1.7.4 bcrypt==3.2.2 (in this case only the hashing possible )
def hash_password(password: str):   
    return pwd_context.hash(password)
def verify_password(plain: str, hashed: str):
    return pwd_context.verify(plain, hashed)
