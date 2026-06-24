from adzoria_envops.anonymizer import anonymize_rows, mask_value


def test_email_is_masked_to_reserved_domain():
    assert mask_value("email", "person@example.com", "salt").endswith("@example.invalid")


def test_masking_is_deterministic_for_same_salt():
    first = mask_value("address_line_1", "10 Market St", "salt")
    second = mask_value("address_line_1", "10 Market St", "salt")
    assert first == second


def test_anonymize_rows_preserves_non_pii_columns():
    row = {
        "first_name": "Kamran",
        "email": "kamran@example.com",
        "account_status": "active",
    }
    masked = anonymize_rows([row], "salt")[0]
    assert masked["first_name"] != "Kamran"
    assert masked["email"] != "kamran@example.com"
    assert masked["account_status"] == "active"
