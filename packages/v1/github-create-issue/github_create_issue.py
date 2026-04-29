import requests

def main(args, ctx=None):
  title = args.get("title")
  body = args.get("body")
  
  if not title:
    return {"error": "title is required"}
  
  repo = ctx.GH_REPO
  token = ctx.GH_TOKEN
  
  url = f"https://api.github.com/repos/{repo}/issues"
  
  headers = {
    "Authorization": f"token {token}",
    "Accept": "application/vnd.github.v3+json"
  }
  
  data = {
    "title": title,
    "body": body or ""
  }
  
  response = requests.post(url, json=data, headers=headers)
  
  if response.status_code == 201:
    return response.json()
  else:
    return {"error": response.json()}
