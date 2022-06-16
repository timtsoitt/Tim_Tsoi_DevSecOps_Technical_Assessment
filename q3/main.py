import boto3
import click
from click_option_group import optgroup, RequiredMutuallyExclusiveOptionGroup
import aws_encryption_sdk
from aws_encryption_sdk.identifiers import CommitmentPolicy

client = aws_encryption_sdk.EncryptionSDKClient(
    commitment_policy=CommitmentPolicy.REQUIRE_ENCRYPT_REQUIRE_DECRYPT
)


@click.command()
@optgroup.group("Basic configuration")
@optgroup.option(
    "--in", type=click.File("rb"), help="The input file name.", required=True
)
@optgroup.option("--out", help="The output file name.", required=True)
@optgroup.option("--key", help="The KMS Key-ID.", required=True)
@optgroup.group(
    "Mode",
    cls=RequiredMutuallyExclusiveOptionGroup,
)
@optgroup.option("-e", is_flag=True, help="Encrypt mode.")
@optgroup.option("-d", is_flag=True, help="Decrypt mode.")
def cli(**kwargs):
    data = kwargs["in"].read()
    out = kwargs["out"]
    key = kwargs["key"]
    is_encrypt = kwargs["e"]

    kms_key_provider = aws_encryption_sdk.StrictAwsKmsMasterKeyProvider(
        key_ids=[
            key,
        ]
    )

    if is_encrypt:
        output, _ = client.encrypt(source=data, key_provider=kms_key_provider)
    else:
        output, _ = client.decrypt(source=data, key_provider=kms_key_provider)

    f = open(out, "wb")
    f.write(output)
    f.close()


if __name__ == "__main__":
    cli()
