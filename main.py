import os


def main() -> None:
    pitch = (
        "Investors, meet the SockDryer 3000: it dries exactly one sock "
        "in eleven hours. The other stays wet on purpose \u2014 it keeps you "
        "humble, and humility, gentlemen, is a growth market."
    )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(pitch + "\n")


if __name__ == "__main__":
    main()
