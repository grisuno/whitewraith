Feature: WWT1 tasking
  Scenario: LZSS roundtrip preserves bytes
    Given a 512-byte binary payload
    When I pack it as a WWT1 frame with mode lzss
    Then unpacking the frame returns the same payload

  Scenario: AES modes need a key
    Given a 64-byte binary payload
    When I pack it as a WWT1 frame with mode aes without a key
    Then packing fails with a key error

  Scenario: Truncated frames are rejected
    Given a valid tasking frame
    When I remove the last 5 bytes
    Then unpacking fails

Feature: Canary contract
  Scenario: Generated canaries follow the contract
    When I generate a canary for scenario S01 profile CEXEC
    Then it matches the frozen contract

  Scenario: Invalid canary candidates are rejected
    Given the canary candidate "WW-CANARY-s01-A-deadbeef"
    Then the contract rejects it
