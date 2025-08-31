permission_level = 10

def update_permissions(user_flag):
  local_permission_level = 5
  local_result = user_flag ^ local_permission_level
  print(f"Local result: {local_result}")
  
  global permission_level
  permission_level ^= user_flag

print(f"Initial global level: {permission_level}")
update_permissions(7)
print(f"Global level after first call: {permission_level}")
update_permissions(10)
print(f"Global level after second call: {permission_level}")