import streamlit as st

from modules.hash_tools import generate_sha256, compare_hashes
from modules.hmac_tools import generate_hmac, verify_hmac
from modules.replay_lab import (
    create_request,
    vulnerable_server,
    protected_server
)

st.set_page_config(
    page_title="CryptoLab",
    page_icon="🔐",
    layout="wide"
)

st.title("🔐 CryptoLab")
st.subheader("Hash Integrity & Authentication Demo")

st.write(
    "An interactive application demonstrating "
    "SHA-256 hashing and HMAC authentication."
)

tab1, tab2, tab3 = st.tabs([
    "SHA-256 Hash Analyzer",
    "HMAC Authentication",
    "Replay Attack Lab"
])

# SHA-256 MODULE
with tab1:
    st.header("SHA-256 Hash Generator")

    message = st.text_area(
        "Enter your message",
        key="hash_message"
    )

    if st.button("Generate SHA-256"):
        if message:
            result = generate_sha256(message)

            st.success("Hash generated successfully!")
            st.code(result)
        else:
            st.warning("Please enter a message.")

    st.divider()

    st.subheader("Hash Comparison")

    message1 = st.text_input("Original message")
    message2 = st.text_input("Modified message")

    if st.button("Compare Messages"):
        if message1 and message2:
            if compare_hashes(message1, message2):
                st.success("Messages have identical hashes.")
            else:
                st.error("Messages have different hashes!")
        else:
            st.warning("Please enter both messages.")

# HMAC MODULE
with tab2:
    st.header("HMAC Authentication")

    hmac_message = st.text_area(
        "Enter your message",
        key="hmac_message"
    )

    secret_key = st.text_input(
        "Enter your secret key",
        type="password"
    )

    if st.button("Generate HMAC"):
        if hmac_message and secret_key:
            result = generate_hmac(
                hmac_message,
                secret_key
            )

            st.session_state["generated_hmac"] = result

            st.success("HMAC generated successfully!")
            st.code(result)
        else:
            st.warning("Please enter a message and secret key.")

    st.divider()

    st.subheader("Verify HMAC")

    received_hmac = st.text_input(
        "Enter HMAC to verify",
        value=st.session_state.get("generated_hmac", "")
    )

    if st.button("Verify Authentication"):
        if hmac_message and secret_key and received_hmac:
            valid = verify_hmac(
                hmac_message,
                secret_key,
                received_hmac
            )

            if valid:
                st.success("Authentication successful! Message is valid.")
            else:
                st.error("Authentication failed! Message or HMAC is invalid.")
        else:
            st.warning("Complete all fields before verification.")

# REPLAY ATTACK MODULE

with tab3:

    st.header("Replay Attack & Defense Simulator")

    st.write(
        "Demonstrate how replay attacks exploit "
        "authenticated messages and how nonce tracking "
        "helps prevent repeated requests."
    )

    message = st.text_input(
        "Enter a message",
        value="Transfer 100 USD"
    )

    secret_key = st.text_input(
        "Secret key",
        value="mysecret123",
        type="password"
    )

    if "replay_request" not in st.session_state:
        st.session_state.replay_request = None

    if "used_nonces" not in st.session_state:
        st.session_state.used_nonces = set()

    if st.button("Generate Authenticated Request"):

        if message and secret_key:

            st.session_state.replay_request = create_request(
                message,
                secret_key
            )

            st.session_state.used_nonces = set()

            st.success("Request generated successfully!")

    request = st.session_state.replay_request

    if request:

        st.subheader("Captured Request")

        st.write("Message:")
        st.code(request["message"])

        st.write("Nonce:")
        st.code(request["nonce"])

        st.write("HMAC Signature:")
        st.code(request["signature"])

        st.divider()

        st.subheader("Scenario 1: Vulnerable Server")

        if st.button("Replay Request (Vulnerable)"):

            result = vulnerable_server(
                request,
                secret_key
            )

            if result:
                st.error(
                    "Request accepted! "
                    "The server has no replay protection."
                )

        st.divider()

        st.subheader("Scenario 2: Protected Server")

        if st.button("Send Request (Protected)"):

            result = protected_server(
                request,
                secret_key,
                st.session_state.used_nonces
            )

            if result:
                st.success(
                    "Request accepted! "
                    "Nonce recorded successfully."
                )
            else:
                st.error(
                    "Request rejected! "
                    "Invalid signature or nonce already used."
                )

st.divider()

st.caption("CryptoLab | Educational Cryptography Project")