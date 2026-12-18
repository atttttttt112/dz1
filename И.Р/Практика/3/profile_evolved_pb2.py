# Generated-compatible protobuf module for the evolved Profile schema.
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf.internal import builder as _builder
from profile_pb2 import DESCRIPTOR as _OLD_DESCRIPTOR

# The evolved descriptor is supplied by profile_pb2, which includes email
# as field number 7 for backward-compatible reading of old messages.
DESCRIPTOR = _OLD_DESCRIPTOR
_globals = globals()
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, "profile_evolved_pb2", _globals)
