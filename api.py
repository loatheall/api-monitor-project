import requests
from datetime import datetime

class BaseTester:
	"""Base class for simple API availability/data checks.

	Stores a target URL and provides helpers for fetching JSON data and
	appending status messages to a local log file.
	"""
	def __init__(self, adress_url):
		"""Create a tester bound to a specific API endpoint.

		Args:
			adress_url: Target endpoint URL.
		"""
		self.url = adress_url
	
	def save_to_log(self, message):
		"""Append a timestamped message to the local log file.

		Args:
			message: Text to write to the log.

		Side effects:
			Appends to a file named `testy_log` in the current working directory.
		"""
		now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
		log_entry = f"[{now}] {message}\n"

		with open("testy_log", "a") as f:
			f.write(log_entry)
	def get_data(self):
		"""Fetch JSON data from the configured URL.

		Returns:
			Parsed JSON (typically a `dict`) on success, otherwise `None`.

		Side effects:
			Writes success/error messages to the log file and prints network errors.
		"""
		try:
			answer = requests.get(self.url, timeout=5)
			answer.raise_for_status()
			self.save_to_log(f"Connected to {self.url}")
			return answer.json()
		except Exception as e:
			self.save_to_log(f"ERROR: {e}")
			print(f"Network Error: {e}")
			return None
class CryptoTester(BaseTester):
	def check_btc(self):
		"""Fetch and display/log the current BTC price in USD.

		Uses `get_data()` and expects a CoinGecko-style JSON response.
		"""
		data = self.get_data()
		price = data['bitcoin']['usd']
		msg = (f"BTC price is: {price} USD")
		print(msg)
		self.save_to_log(msg)

class WeatherTester(BaseTester):
	def check_bydgoszcz(self):
		"""Fetch and display/log the current temperature for Bydgoszcz.

		Uses `get_data()` and expects an Open-Meteo-style JSON response.
		"""
		data = self.get_data()
		if data:
			temp = data['current_weather']['temperature']
			msg = (f"Temperature in Bydgoszcz: {temp}°C")
			print(msg)
			self.save_to_log(msg)

btc_link = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"

BTC_Tester = CryptoTester(btc_link)
BTC_Tester.check_btc()

weather_link = "https://api.open-meteo.com/v1/forecast?latitude=53.12&longitude=17.99&current_weather=true"
Weather_Tester = WeatherTester(weather_link)
Weather_Tester.check_bydgoszcz()
