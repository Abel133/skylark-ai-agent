import requests
import os

MONDAY_API_KEY = "eyJhbGciOiJIUzI1NiJ9.eyJ0aWQiOjYzMTAxNTU5NywiYWFpIjoxMSwidWlkIjoxMDA4MTI5NTAsImlhZCI6IjIwMjYtMDMtMTBUMDY6MzQ6NDIuOTc2WiIsInBlciI6Im1lOndyaXRlIiwiYWN0aWQiOjM0MTUzNDA3LCJyZ24iOiJhcHNlMiJ9.nCnQQpOEsnJagv69e4Vk3mkadsdc3rduZzBPkg2WTls"

url = "https://api.monday.com/v2"

headers = {
    "Authorization": MONDAY_API_KEY,
    "Content-Type": "application/json"
}

def get_board_items(board_id):

    query = f"""
    query {{
      boards(ids: {board_id}) {{
        items_page {{
          items {{
            name
            column_values {{
              text
              column {{
                title
              }}
            }}
          }}
        }}
      }}
    }}
    """

    response = requests.post(url, json={'query': query}, headers=headers, verify=False)

    data = response.json()

    print("MONDAY RESPONSE:", data)   # 👈 This prints the real error

    return data