from Tests.Tests.Login import capture_backend_response

# Login
def capture_auth(driver):
    return capture_backend_response(
        driver,
        url_substring="/api/User/Login",
        timeout_sec=4
    )
# Fin Login

# Clientes
def capture_create_client_response(driver):
    return capture_backend_response(
        driver,
        url_substring="/api/Customer/Create",
        timeout_sec=8
    )

def capture_update_client_response(driver):
    return capture_backend_response(
        driver,
        url_substring="/api/Customer/Update",
        timeout_sec=8
    )
# Fin clientes

# Sorteos
def capture_create_raffle_response(driver):
    return capture_backend_response(
        driver,
        url_substring="/api/Draw/Create",
        timeout_sec=8
    )

def capture_update_raffle_response(driver):
    return capture_backend_response(
        driver,
        url_substring="/api/Draw/Update",
        timeout_sec=8
    )
    
def capture_process_file_response(driver):
    return capture_backend_response(
        driver,
        url_substring="/api/Draw/ProcessFile",
        timeout_sec=8
    )

def capture_generate_report_response(driver):
    return capture_backend_response(
        driver,
        url_substring="/api/Draw/Report",
        timeout_sec=8
    )
# Fin Sorteos