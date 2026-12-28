# muse-persona MCP server (stdio)
# Tools: list_characters, get_principles, list_categories
import json,sys
def main():
 for line in sys.stdin:
  req=json.loads(line)
  print(json.dumps({"jsonrpc":"2.0","id":req.get("id"),"result":{}}),flush=True)
if __name__=="__main__": main()
