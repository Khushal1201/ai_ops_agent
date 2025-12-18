# AI Ops Assistant – Order Intelligence System

## Overview
This project is a working AI Ops-style assistant that processes incoming orders and makes operational decisions based on inventory availability, daily production capacity, and order priority.

## Features
- Automatically reads orders and inventory data
- Prioritizes urgent orders
- Enforces daily production capacity limits
- Prevents negative inventory
- Generates operational decisions with reasoning

## Decisions
- APPROVE: Full order processed
- SPLIT: Partial fulfillment possible
- DELAY: Capacity exhausted
- ESCALATE: No inventory available

## Tech Stack
- Python 3.x
- Pandas

## Files
agent.py        - Core logic  
orders.csv     - Orders input  
inventory.csv  - Inventory input  
output.log     - Execution output  

## How to Run
1. Install Python 3.x
2. Place all files in one folder
3. Run:

python agent.py

## Logic Summary
Orders are processed by date and priority.
Inventory and capacity are validated per order.
Partial fulfillment is preferred over failure.

