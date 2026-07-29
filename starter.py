from sdk import AWXDetectiveSDK, Transaction
from print_color import print

######## Fill in Username and Password ########
USERNAME = ""
PASSWORD = ""


def should_process(transaction: Transaction) -> bool:
    ####### Implement Logic Here #######
    return False


#### Example Transaction ####
"""
{
    "transactionId" : "24f86239-e075-4dde-baae-6e100a4f85a0",
    "transactionCurrency" : "SGD",
    "transactionAmount" : 111.9189189189189,
    "merchant" : "0188841Crimson ParkCHe it not one little bit and then something went bump how that bump made us jump",
    "card" : {
        "cardId" : "c978f39c-f694-4f68-b76d-62b6a8fc36e1",
        "accountId" : "784fa625-51e7-4686-9e90-519e462ec5d3",
        "issuedLocation" : "VN",
        "number" : "83620756027552393",
        "expiryMonth" : 2,
        "expiryYear" : 29,
        "cvv" : 809,
        "checksum" : "2c1e3bb558e1ad8857874f7448487faf9180a776a7733cd8eff258ba3f00e3be",
        "transactionLimit" : {
            "amount" : 78.42072523956391,
            "currency" : "USD"
        },
        "dynamicRules" : [ "issuedLocation NOT = VN" ]
    },
}
"""

##### Do not modify below this line #####
if __name__ == "__main__":
    sdk = AWXDetectiveSDK(USERNAME, PASSWORD)
    sdk.run(should_process)
