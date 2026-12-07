import time
from machine import Pin

ON = 1
OFF = 0

def wait_for(state: int, pin: Pin):
    """wait until specified pin is in the specified state"""
    while pin.value() != state:
        time.sleep_us(10)

def send(data: list, clock_speed: int, data_pin: Pin, clock_pin: Pin) -> bool:
    """Send a message over specified pins; returns success."""
    half_period = clock_speed // 2
    for bit in data:
        data_pin.value(bit)
        clock_pin.value(ON)
        time.sleep_us(half_period)
        clock_pin.value(OFF)
        time.sleep_us(half_period)
    return True

def receive(data_pin: Pin, clock_pin: Pin, num_bits: int = 4) -> tuple:
    """Receive a message over specified pins; returns (message, success)."""

    data = []
    for _ in range(num_bits):
        wait_for(ON, clock_pin)
        data.append(data_pin.value())
        wait_for(OFF, clock_pin)

    return (data, True)