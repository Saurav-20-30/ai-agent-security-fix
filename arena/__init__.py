"""TrapDoor Arena: an attack playground that runs the real assistant.

Nothing here is pretend. run_attack() builds a real Request and calls the real
handle() from the assistant package, with the same worst-case model the tests use.
The Arena only records what the model tried and what the assistant did about it.
"""
