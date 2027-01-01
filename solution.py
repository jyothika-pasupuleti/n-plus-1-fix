def get_orders(db):
  rows = db.execute("""
  select o.id,o.total,c.name
  from orders o
  join customers c on c.id = customer_id
  limit 50
  """).fetchall()

  ans = []

  for r in rows:
    ans.append({
      "id":r[0],
      "total":r[1],
      "customer_name":r[2]
    })
  return ans
  
  
  
  
  
  
  
  
  )
