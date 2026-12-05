"""Mocking with unittest.mock: python3 example.py"""

import asyncio
import datetime
import random
from unittest.mock import AsyncMock, MagicMock, Mock, create_autospec, patch


# Code under test ------------------------------------------------------
class WeatherClient:
    def get_temp(self, city: str) -> float:
        raise RuntimeError("asli network call! test mein nahi hona chahiye")

def clothing_advice(client: WeatherClient, city: str) -> str:
    try:
        t = client.get_temp(city)
    except ConnectionError:
        return "weather unavailable"
    return "jacket pehno" if t < 15 else "t-shirt chalega"

def greeting() -> str:
    return "Good morning" if datetime.datetime.now().hour < 12 else "Good evening"

def roll_dice() -> int:
    return random.randint(1, 6)


# 1. return_value + call assertions
client = Mock()
client.get_temp.return_value = 8.0
print("1.", clothing_advice(client, "Shimla"))
client.get_temp.assert_called_once_with("Shimla")
print("   call_args:", client.get_temp.call_args, "| count:", client.get_temp.call_count)

# 2. side_effect: exception
client.get_temp.side_effect = ConnectionError("timeout")
print("2.", clothing_advice(client, "Delhi"))

# 3. side_effect: sequence (har call pe alag)
seq = Mock(side_effect=[30.0, 10.0, ConnectionError()])
c = Mock(get_temp=seq)
print("3.", [clothing_advice(c, "X") for _ in range(3)])

# 4. autospec: galat signature pakdo
spec_client = create_autospec(WeatherClient, instance=True)
spec_client.get_temp.return_value = 20.0
print("4.", clothing_advice(spec_client, "Goa"))
try:
    spec_client.get_temp("Goa", "extra-arg")
except TypeError as e:
    print("   autospec ne pakda:", e)
try:
    spec_client.get_temperature("Goa")
except AttributeError as e:
    print("   typo pakda:", e)

# 5. patch: time (jahan use hota hai wahan patch -> is module mein 'datetime')
nine_am = datetime.datetime(2026, 1, 1, 9, 0)      # patch se PEHLE banao (andar datetime khud mock hoga)
nine_pm = datetime.datetime(2026, 1, 1, 21, 0)
with patch(f"{__name__}.datetime") as mock_dt:
    mock_dt.datetime.now.return_value = nine_am
    morning = greeting()
    mock_dt.datetime.now.return_value = nine_pm
    evening = greeting()
print("5. patched time:", morning, "|", evening)

# 6. patch.object: random fix
with patch.object(random, "randint", return_value=6) as fake_rand:
    print("6. dice (fixed):", [roll_dice() for _ in range(3)], "| called", fake_rand.call_count, "times")

# 7. MagicMock: dunder methods (context manager, len, iter)
m = MagicMock()
m.__len__.return_value = 3
m.__iter__.return_value = iter(["a", "b"])
with m as ctx:
    pass
print("7. len:", len(m), "| iter:", list(m), "| __enter__ called:", m.__enter__.called)

# 8. AsyncMock
async def fetch_profile(api, uid):
    data = await api.get(f"/users/{uid}")
    return data["name"]

api = AsyncMock()
api.get.return_value = {"name": "Ravi"}
print("8. async:", asyncio.run(fetch_profile(api, 7)), "|", api.get.await_args)
