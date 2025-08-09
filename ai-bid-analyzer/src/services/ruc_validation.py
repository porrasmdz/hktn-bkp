def validate_ruc(ruc):
    """
    Validates the contractor's RUC using an external service.

    Parameters:
    ruc (str): The RUC number to validate.

    Returns:
    bool: True if the RUC is valid, False otherwise.
    """
    import requests
    from config.settings import RUC_VALIDATION_URL

    try:
        response = requests.get(f"{RUC_VALIDATION_URL}/{ruc}")
        response.raise_for_status()
        data = response.json()

        # Assuming the response contains a field 'valid' indicating the RUC validity
        return data.get('valid', False)

    except requests.exceptions.RequestException as e:
        print(f"Error validating RUC: {e}")
        return False