def parse_and_validate(cidr_input):
    #splits the input subnet into 2 parts on '/'
    parts = cidr_input.strip().split("/")
    #validates if the splited input is into 2 parts 
    if len(parts) != 2:
        raise ValueError("Format must be IP/prefix (e.g., 192.168.10.45/26)")
    #assign the value for the splited parts 
    ip_str, prefix_str = parts
def ip_to_binary(octets):
    # Turn each number into an 8-bit binary string (e.g., 192 -> "11000000")
    # and glue all 4 together into one 32-character string.
    bits = ""
    for octet in octets:
        bits += format(octet, "08b")
    return bits

def binary_to_ip(bits):
    # Chop the 32-character string back into 4 chunks of 8 bits,
    # convert each chunk back to a normal number, and join with dots.
    octets = []
    for i in range(0, 32, 8):
        chunk = bits[i : i + 8]
        octets.append(str(int(chunk, 2)))
    return ".".join(octets)

def calculate_subnet(cidr_input):
    octets, prefix = parse_and_validate(cidr_input)
    ip_bits = ip_to_binary(octets)
    host_bits = 32 - prefix

    # 1. Subnet mask: prefix "1"s followed by host_bits "0"s
    mask_bits = ("1" * prefix) + ("0" * host_bits)

    # 2. Keep the network portion, replace the host portion
    network_prefix_bits = ip_bits[:prefix]
    network_bits = network_prefix_bits + ("0" * host_bits)
    broadcast_bits = network_prefix_bits + ("1" * host_bits)

    # 3. Usable host range & count
    if prefix <= 30:
        first_usable_bits = network_bits[:-1] + "1"
        last_usable_bits = broadcast_bits[:-1] + "0"
        usable_hosts = (2 ** host_bits) - 2
    elif prefix == 31:
        first_usable_bits = network_bits
        last_usable_bits = broadcast_bits
        usable_hosts = 2
    else:  # /32 single host
        first_usable_bits = network_bits
        last_usable_bits = network_bits
        usable_hosts = 1

    return {
        "cidr": f"{binary_to_ip(ip_bits)}/{prefix}",
        "subnet_mask": binary_to_ip(mask_bits),
        "network": binary_to_ip(network_bits),
        "first_usable": binary_to_ip(first_usable_bits),
        "last_usable": binary_to_ip(last_usable_bits),
        "broadcast": binary_to_ip(broadcast_bits),
        "usable_hosts": usable_hosts,
    }