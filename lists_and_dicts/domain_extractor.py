"""Extract the domain name from a web address."""

from urllib.parse import urlparse


def get_domain(url):
    """Return the domain in a full URL, without a leading 'www.'."""
    hostname = urlparse(url).hostname or ""
    return hostname.removeprefix("www.")


def main():
    """Ask for a URL and print its domain."""
    url = input("Enter a URL, including https://: ")
    domain = get_domain(url)
    if domain:
        print(f"Domain name: {domain}")
    else:
        print("I couldn't find a domain in that URL.")


if __name__ == "__main__":
    main()
