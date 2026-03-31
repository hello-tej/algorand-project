from pyteal import *
from beaker import *


app = Application("VaultTracker")


# -------------------------------
# Create App
# -------------------------------
@app.create
def create():
    return Seq(
        App.globalPut(Bytes("total_savings"), Int(0))
    )


# -------------------------------
# Deposit Method
# -------------------------------
@app.external
def deposit(amount: abi.Uint64):
    return Seq(
        App.globalPut(
            Bytes("total_savings"),
            App.globalGet(Bytes("total_savings")) + amount.get()
        )
    )


# -------------------------------
# Get Savings
# -------------------------------
@app.external
def get_savings(*, output: abi.Uint64):
    return output.set(
        App.globalGet(Bytes("total_savings"))
    )