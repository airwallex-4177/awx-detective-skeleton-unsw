import asyncio
import json
import signal
import ssl
from dataclasses import dataclass
from typing import Dict, Tuple, TypedDict, Callable, Literal

import certifi
import requests
import websockets
from print_color import print

currenciesDict = {
    "USDUSD": 1.000000000,
    "EURUSD": 1.080000000,
    "JPYUSD": 0.006700000,
    "GBPUSD": 1.270000000,
    "AUDUSD": 0.660000000,
    "CADUSD": 0.740000000,
    "CHFUSD": 1.100000000,
    "CNYUSD": 0.140000000,
    "SEKUSD": 0.093000000,
    "NZDUSD": 0.610000000,
    "MXNUSD": 0.058000000,
    "SGDUSD": 0.740000000,
    "HKDUSD": 0.130000000,
    "NOKSGD": 0.124324324,
    "NOKSEK": 0.989247312,
    "KRWAUD": 0.001136364,
    "KRWCAD": 0.001013514,
    "TRYCNY": 0.221428571,
    "INRCNY": 0.085714286,
    "INRKRW": 16.000000000,
    "BRLKRW": 253.333333333,
    "BRLMXN": 3.275862069,
    "ZARHKD": 0.407692308,
    "RUBMXN": 0.189655172,
    "DKKBRL": 0.736842105,
    "DKKCAD": 0.189189189,
    "PLNINR": 20.833333333,
    "PLNHKD": 1.923076923,
    "THBKRW": 36.000000000,
    "THBPLN": 0.108000000,
    "IDRZAR": 0.001169811,
    "IDRCAD": 0.000083784,
    "HUFTRY": 0.090322581,
    "HUFSEK": 0.030107527,
    "CZKMXN": 0.741379310,
    "CZKINR": 3.583333333,
    "ILSSGD": 0.364864865,
    "CLPMXN": 0.018965517,
    "CLPINR": 0.091666667,
    "PHPKRW": 24.000000000,
    "PHPCZK": 0.418604651,
    "AEDCHF": 0.245454545,
    "AEDINR": 22.500000000,
    "COPRUB": 0.023636364,
    "SARZAR": 5.094339623,
    "SARCAD": 0.364864865,
    "MYRINR": 17.500000000,
    "MYRRUB": 19.090909091,
    "RONPLN": 0.880000000,
    "RONHUF": 78.571428571,
    "PENRON": 1.227272727,
    "PENTHB": 10.000000000,
    "ARSEUR": 0.001111111,
    "EGPPEN": 0.077777778,
    "NGNCAD": 0.000905405,
    "BDTCZK": 0.211627907,
    "BDTMYR": 0.043333333,
    "VNDTHB": 0.001444444,
    "USDEUR": 0.925925926,
    "USDJPY": 149.253731343,
    "USDGBP": 0.787401575,
    "USDAUD": 1.515151515,
    "USDCAD": 1.351351351,
    "USDCHF": 0.909090909,
    "USDCNY": 7.142857143,
    "USDSEK": 10.752688172,
    "USDNZD": 1.639344262,
    "USDMXN": 17.241379310,
    "USDSGD": 1.351351351,
    "USDHKD": 7.692307692,
    "SGDNOK": 8.043478261,
    "SEKNOK": 1.010869565,
    "AUDKRW": 880.000000000,
    "CADKRW": 986.666666667,
    "CNYTRY": 4.516129032,
    "CNYINR": 11.666666667,
    "KRWINR": 0.062500000,
    "KRWBRL": 0.003947368,
    "MXNBRL": 0.305263158,
    "HKDZAR": 2.452830189,
    "MXNRUB": 5.272727273,
    "BRLDKK": 1.357142857,
    "CADDKK": 5.285714286,
    "INRPLN": 0.048000000,
    "HKDPLN": 0.520000000,
    "KRWTHB": 0.027777778,
    "PLNTHB": 9.259259259,
    "ZARIDR": 854.838709677,
    "CADIDR": 11935.483870968,
    "TRYHUF": 11.071428571,
    "SEKHUF": 33.214285714,
    "MXNCZK": 1.348837209,
    "INRCZK": 0.279069767,
    "SGDILS": 2.740740741,
    "MXNCLP": 52.727272727,
    "INRCLP": 10.909090909,
    "KRWPHP": 0.041666667,
    "CZKPHP": 2.388888889,
    "CHFAED": 4.074074074,
    "INRAED": 0.044444444,
    "RUBCOP": 42.307692308,
    "ZARSAR": 0.196296296,
    "CADSAR": 2.740740741,
    "INRMYR": 0.057142857,
    "RUBMYR": 0.052380952,
    "PLNRON": 1.136363636,
    "HUFRON": 0.012727273,
    "RONPEN": 0.814814815,
    "THBPEN": 0.100000000,
    "EURARS": 900.000000000,
    "PENEGP": 12.857142857,
    "CADNGN": 1104.477611940,
    "CZKBDT": 4.725274725,
    "MYRBDT": 23.076923077,
    "THBVND": 692.307692308,
}

def perform_conversion(sourceCurrency: str, targetCurrency: str):
    input = sourceCurrency + targetCurrency
    if input in currenciesDict:
        return currenciesDict[input]
    else:
        return None

@dataclass(frozen=True)
class TransactionLimit:
    amount: float
    currency: str


@dataclass(frozen=True)
class CardDetails:
    cardId: str
    accountId: str
    issuedLocation: str
    number: str
    expiryMonth: int
    expiryYear: int
    cvv: int
    checksum: str
    transactionLimit: TransactionLimit
    dynamicRules: list

@dataclass(frozen=True)
class Transaction:
    id: str
    transactionId: str
    transactionCurrency: str
    transactionAmount: float
    merchant: str
    cardDetails: CardDetails


# ==============================================================================
# Airwallex Bins
# ==============================================================================

CustomerType = Literal["Enterprise", "SME"]

AIRWALLEX_BINS: Dict[str, CustomerType] = {
    "402633": "Enterprise",
    "552187": "Enterprise",
    "370002": "Enterprise",
    "601105": "Enterprise",
    "455938": "Enterprise",
    "520091": "Enterprise",
    "340788": "Enterprise",
    "644003": "Enterprise",
    "752981": "SME",
    "183562": "SME",
    "328495": "SME",
    "610834": "SME",
    "297516": "SME",
    "864203": "SME",
    "509178": "SME",
    "146329": "SME",
    "485730": "SME",
}


# ==============================================================================
# Currencies
# ==============================================================================

class CurrencyInfo(TypedDict):
    name: str
    can_convert_to_usd_directly: bool


CURRENCIES: Dict[str, CurrencyInfo] = {
    "USD": {"name": "United States Dollar", "can_convert_to_usd_directly": True},
    "EUR": {"name": "Euro", "can_convert_to_usd_directly": True},
    "JPY": {"name": "Japanese Yen", "can_convert_to_usd_directly": True},
    "GBP": {"name": "Pound Sterling", "can_convert_to_usd_directly": True},
    "AUD": {"name": "Australian Dollar", "can_convert_to_usd_directly": True},
    "CAD": {"name": "Canadian Dollar", "can_convert_to_usd_directly": True},
    "CHF": {"name": "Swiss Franc", "can_convert_to_usd_directly": True},
    "CNY": {"name": "Chinese Yuan", "can_convert_to_usd_directly": True},
    "SEK": {"name": "Swedish Krona", "can_convert_to_usd_directly": True},
    "NZD": {"name": "New Zealand Dollar", "can_convert_to_usd_directly": True},
    "MXN": {"name": "Mexican Peso", "can_convert_to_usd_directly": True},
    "SGD": {"name": "Singapore Dollar", "can_convert_to_usd_directly": True},
    "HKD": {"name": "Hong Kong Dollar", "can_convert_to_usd_directly": True},
    "NOK": {"name": "Norwegian Krone", "can_convert_to_usd_directly": False},
    "KRW": {"name": "South Korean Won", "can_convert_to_usd_directly": False},
    "TRY": {"name": "Turkish Lira", "can_convert_to_usd_directly": False},
    "INR": {"name": "Indian Rupee", "can_convert_to_usd_directly": False},
    "BRL": {"name": "Brazilian Real", "can_convert_to_usd_directly": False},
    "ZAR": {"name": "South African Rand", "can_convert_to_usd_directly": False},
    "RUB": {"name": "Russian Ruble", "can_convert_to_usd_directly": False},
    "DKK": {"name": "Danish Krone", "can_convert_to_usd_directly": False},
    "PLN": {"name": "Polish Złoty", "can_convert_to_usd_directly": False},
    "THB": {"name": "Thai Baht", "can_convert_to_usd_directly": False},
    "IDR": {"name": "Indonesian Rupiah", "can_convert_to_usd_directly": False},
    "HUF": {"name": "Hungarian Forint", "can_convert_to_usd_directly": False},
    "CZK": {"name": "Czech Koruna", "can_convert_to_usd_directly": False},
    "ILS": {"name": "Israeli New Shekel", "can_convert_to_usd_directly": False},
    "CLP": {"name": "Chilean Peso", "can_convert_to_usd_directly": False},
    "PHP": {"name": "Philippine Peso", "can_convert_to_usd_directly": False},
    "AED": {"name": "UAE Dirham", "can_convert_to_usd_directly": False},
    "COP": {"name": "Colombian Peso", "can_convert_to_usd_directly": False},
    "SAR": {"name": "Saudi Riyal", "can_convert_to_usd_directly": False},
    "MYR": {"name": "Malaysian Ringgit", "can_convert_to_usd_directly": False},
    "RON": {"name": "Romanian Leu", "can_convert_to_usd_directly": False},
    "PEN": {"name": "Peruvian Sol", "can_convert_to_usd_directly": False},
    "ARS": {"name": "Argentine Peso", "can_convert_to_usd_directly": False},
    "EGP": {"name": "Egyptian Pound", "can_convert_to_usd_directly": False},
    "NGN": {"name": "Nigerian Naira", "can_convert_to_usd_directly": False},
    "BDT": {"name": "Bangladeshi Taka", "can_convert_to_usd_directly": False},
    "VND": {"name": "Vietnamese Dong", "can_convert_to_usd_directly": False},
}


# ==============================================================================
# Country Codes
# ==============================================================================

COUNTRY_CODES: Dict[str, str] = {
    "US": "United States",
    "EU": "European Union",
    "JP": "Japan",
    "GB": "United Kingdom",
    "AU": "Australia",
    "CA": "Canada",
    "CH": "Switzerland",
    "CN": "China",
    "SE": "Sweden",
    "NZ": "New Zealand",
    "MX": "Mexico",
    "SG": "Singapore",
    "HK": "Hong Kong",
    "NO": "Norway",
    "KR": "South Korea",
    "TR": "Turkey",
    "IN": "India",
    "BR": "Brazil",
    "ZA": "South Africa",
    "RU": "Russia",
    "DK": "Denmark",
    "PL": "Poland",
    "TH": "Thailand",
    "ID": "Indonesia",
    "HU": "Hungary",
    "CZ": "Czech Republic",
    "IL": "Israel",
    "CL": "Chile",
    "PH": "Philippines",
    "AE": "United Arab Emirates",
    "CO": "Colombia",
    "SA": "Saudi Arabia",
    "MY": "Malaysia",
    "RO": "Romania",
    "PE": "Peru",
    "AR": "Argentina",
    "EG": "Egypt",
    "NG": "Nigeria",
    "BD": "Bangladesh",
    "VN": "Vietnam",
}


##### DO NOT CHANGE BELOW THIS LINE #####
class ApprovalDecision(TypedDict):
    id: str
    approval: bool


class AWXDetectiveSDK:
    APP_URL = "http://209.38.88.84:8080/api/v0/login"
    WEBSOCKET_URL = "ws://209.38.88.84:8080/api/v0/transaction_feed"
    DISPLAY_NAME_URL = "http://209.38.88.84:8080/api/v0/me/display-name"
    
    def __init__(self, username: str, password: str):
        self.username = username
        self.password = password
    
    def parse_transaction(self, message: str) -> Transaction | None:
        if message.startswith('{"id"'):
            try:
                transaction_data = json.loads(message)

                card_details_data = transaction_data.pop("cardDetails", {})

                transaction_limit_data = card_details_data.pop("transactionLimit", {})
                transaction_limit = TransactionLimit(**transaction_limit_data)

                dynamic_rules = card_details_data.pop("dynamicRules", [])

                card_details = CardDetails(
                    **card_details_data, transactionLimit=transaction_limit, dynamicRules=dynamic_rules
                )

                transaction = Transaction(**transaction_data, cardDetails=card_details)
                return transaction

            except json.JSONDecodeError:
                print("Failed to decode JSON message:", message, color="magenta")
                return None

            except KeyError as e:
                print(f"Missing key in transaction data: {e}", color="magenta")
                return None

        else:
            print("Server response:", message, color="yellow")
            return None

    def handle_transaction(self, transaction: Transaction, should_process_func: Callable[[Transaction], bool]) -> ApprovalDecision:
        should_process_transaction = should_process_func(transaction)

        decision: ApprovalDecision = {
            "id": transaction.id,
            "approval": should_process_transaction,
        }
        return decision

    async def listen_to_transactions(self, ssl_context: ssl.SSLContext, jwt: str, should_process_func: Callable[[Transaction], bool]) -> None:
        headers = {"Authorization": f"Bearer {jwt}"}

        async with websockets.connect(
            self.WEBSOCKET_URL, additional_headers=headers, ssl=None
        ) as websocket:
            try:
                async for message in websocket:
                    transaction = self.parse_transaction(message)  # type: ignore

                    if transaction:
                        decision = self.handle_transaction(transaction, should_process_func)
                        await websocket.send(json.dumps(decision))

            except websockets.exceptions.ConnectionClosed as e:
                print(f"Connection closed: {e.code}", color="magenta")
            except Exception as e:
                print(f"Error: {e}", color="magenta")

    def setup_and_auth(self) -> Tuple[ssl.SSLContext, str]:
        ssl_context = ssl.create_default_context()
        ssl_context.load_verify_locations(certifi.where())

        payload = json.dumps({"username": self.username, "password": self.password})
        headers = {"Content-Type": "application/json"}

        response = requests.request("POST", self.APP_URL, headers=headers, data=payload)
        try:
            data = json.loads(response.text)
        except Exception as e:
            raise ValueError("Incorrect Username Or Password!", e)

        jwt = data.get("token")
        return ssl_context, jwt

    def update_display_name(self, display_name: str) -> None:
        if not 1 <= len(display_name) <= 64:
            raise ValueError("Display name must be between 1 and 64 characters.")

        _, jwt = self.setup_and_auth()
        response = requests.put(
            self.DISPLAY_NAME_URL,
            headers={"Authorization": f"Bearer {jwt}"},
            json={"displayName": display_name},
        )
        response.raise_for_status()

    async def shutdown(self, loop) -> None:
        tasks = [t for t in asyncio.all_tasks() if t is not asyncio.current_task()]
        for task in tasks:
            task.cancel()
        await asyncio.gather(*tasks, return_exceptions=True)
        loop.stop()

    def run(self, should_process_func: Callable[[Transaction], bool]) -> None:
        loop = asyncio.new_event_loop()
        for sig in (signal.SIGINT, signal.SIGTERM):
            loop.add_signal_handler(sig, lambda: asyncio.create_task(self.shutdown(loop)))

        try:
            ssl_context, jwt = self.setup_and_auth()
            loop.run_until_complete(self.listen_to_transactions(ssl_context, jwt, should_process_func))
        except asyncio.exceptions.CancelledError:
            pass
        finally:
            loop.close()
