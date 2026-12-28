// SPDX-License-Identifier: MIT OR Apache-2.0

#ifndef LIBRICE_PROTO_H
#define LIBRICE_PROTO_H


#define RICE_PROTO_MAJOR 0
#define RICE_PROTO_MINOR 4
#define RICE_PROTO_PATCH 3


#include <stdarg.h>
#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>
#include <stdlib.h>

/**
 * The state of a component
 */
enum RiceComponentConnectionState
#ifdef __cplusplus
  : uint32_t
#endif // __cplusplus
 {
    /**
     * Component is in initial state and no connectivity checks are in progress.
     */
    RICE_COMPONENT_CONNECTION_STATE_NEW,
    /**
     * Connectivity checks are in progress for this candidate
     */
    RICE_COMPONENT_CONNECTION_STATE_CONNECTING,
    /**
     * A [`CandidatePair`](crate::candidate::CandidatePair`) has been selected for this component
     */
    RICE_COMPONENT_CONNECTION_STATE_CONNECTED,
    /**
     * No connection could be found for this Component
     */
    RICE_COMPONENT_CONNECTION_STATE_FAILED,
};
#ifndef __cplusplus
typedef uint32_t RiceComponentConnectionState;
#endif // __cplusplus

/**
 * The address family.
 */
enum RiceAddressFamily
#ifdef __cplusplus
  : uint32_t
#endif // __cplusplus
 {
    /**
     * IP version 4.
     */
    RICE_ADDRESS_FAMILY_IPV4 = 1,
    /**
     * IP version 6.
     */
    RICE_ADDRESS_FAMILY_IPV6,
};
#ifndef __cplusplus
typedef uint32_t RiceAddressFamily;
#endif // __cplusplus

/**
 * The type of the candidate
 */
enum RiceCandidateType
#ifdef __cplusplus
  : uint32_t
#endif // __cplusplus
 {
    /**
     * The candidate is a local network interface
     */
    RICE_CANDIDATE_TYPE_HOST,
    /**
     * The candidate was discovered from incoming data
     */
    RICE_CANDIDATE_TYPE_PEER_REFLEXIVE,
    /**
     * The candidate was discovered by asking an external server (STUN/TURN)
     */
    RICE_CANDIDATE_TYPE_SERVER_REFLEXIVE,
    /**
     * The candidate will relay all data through an external server (TURN).
     */
    RICE_CANDIDATE_TYPE_RELAYED,
};
#ifndef __cplusplus
typedef uint32_t RiceCandidateType;
#endif // __cplusplus

/**
 * Errors when processing an operation.
 */
enum RiceError
#ifdef __cplusplus
  : int32_t
#endif // __cplusplus
 {
    /**
     * Not an error. The operation was completed successfully.
     */
    RICE_ERROR_SUCCESS = 0,
    /**
     * The operation failed for an unspecified reason.
     */
    RICE_ERROR_FAILED = -1,
    /**
     * A required resource was not found.
     */
    RICE_ERROR_RESOURCE_NOT_FOUND = -2,
    /**
     * The operation is already in progress.
     */
    RICE_ERROR_ALREADY_IN_PROGRESS = -3,
};
#ifndef __cplusplus
typedef int32_t RiceError;
#endif // __cplusplus

/**
 * A feature.
 */
enum RiceFeature
#ifdef __cplusplus
  : int32_t
#endif // __cplusplus
 {
    /**
     * The configuration will automatically be used when supported.
     */
    RICE_FEATURE_DISABLED = -1,
    /**
     * The configuration will automatically be used when supported.
     */
    RICE_FEATURE_AUTO = 0,
    /**
     * The configuration is enabled and required.
     */
    RICE_FEATURE_REQUIRED = 1,
};
#ifndef __cplusplus
typedef int32_t RiceFeature;
#endif // __cplusplus

/**
 * The supported authentication mechanisms.
 */
enum RiceIntegrityAlgorithm
#ifdef __cplusplus
  : uint32_t
#endif // __cplusplus
 {
    /**
     * The SHA-1 HMAC.
     */
    RICE_INTEGRITY_ALGORITHM_SHA1,
    /**
     * The SHA-256 HMAC.
     */
    RICE_INTEGRITY_ALGORITHM_SHA256,
};
#ifndef __cplusplus
typedef uint32_t RiceIntegrityAlgorithm;
#endif // __cplusplus

/**
 * Errors produced when parsing a candidate
 */
enum RiceParseCandidateError
#ifdef __cplusplus
  : int32_t
#endif // __cplusplus
 {
    /**
     * No error.
     */
    RICE_PARSE_CANDIDATE_ERROR_SUCCESS = 0,
    /**
     * Not a candidate message.
     */
    RICE_PARSE_CANDIDATE_ERROR_NOT_CANDIDATE = -1,
    /**
     * Invalid foundation value.
     */
    RICE_PARSE_CANDIDATE_ERROR_BAD_FOUNDATION = -2,
    /**
     * Invalid component id.
     */
    RICE_PARSE_CANDIDATE_ERROR_BAD_COMPONENT_ID = -3,
    /**
     * Invalid transport type.
     */
    RICE_PARSE_CANDIDATE_ERROR_BAD_TRANSPORT_TYPE = -4,
    /**
     * Invalid priority value.
     */
    RICE_PARSE_CANDIDATE_ERROR_BAD_PRIORITY = -5,
    /**
     * Invalid network address.
     */
    RICE_PARSE_CANDIDATE_ERROR_BAD_ADDRESS = -6,
    /**
     * Invalid candidate type.
     */
    RICE_PARSE_CANDIDATE_ERROR_BAD_CANDIDATE_TYPE = -7,
    /**
     * Invalid extension format.
     */
    RICE_PARSE_CANDIDATE_ERROR_BAD_EXTENSION = -8,
    /**
     * Data is not well formed.
     */
    RICE_PARSE_CANDIDATE_ERROR_MALFORMED = -9,
};
#ifndef __cplusplus
typedef int32_t RiceParseCandidateError;
#endif // __cplusplus

/**
 * The type of the TCP candidate.
 */
enum RiceTcpType
#ifdef __cplusplus
  : uint32_t
#endif // __cplusplus
 {
    /**
     * Not a TCP candidate.
     */
    RICE_TCP_TYPE_NONE,
    /**
     * The candidate address will connect to a remote address.
     */
    RICE_TCP_TYPE_ACTIVE,
    /**
     * The candidate will listen for incominng TCP connections.
     */
    RICE_TCP_TYPE_PASSIVE,
    /**
     * Simultaneous open.  The candidate will both listen for incoming connections, and connect to
     * remote addresses.
     */
    RICE_TCP_TYPE_SO,
};
#ifndef __cplusplus
typedef uint32_t RiceTcpType;
#endif // __cplusplus

/**
 * The TLS variant.
 */
enum RiceTlsVariant
#ifdef __cplusplus
  : uint32_t
#endif // __cplusplus
 {
    /**
     * Openssl.
     */
    RICE_TLS_VARIANT_OPENSSL = 1,
    /**
     * Rustls.
     */
    RICE_TLS_VARIANT_RUSTLS = 2,
    /**
     * Dimpl.
     */
    RICE_TLS_VARIANT_DIMPL = 3,
};
#ifndef __cplusplus
typedef uint32_t RiceTlsVariant;
#endif // __cplusplus

/**
 * The transport family
 */
enum RiceTransportType
#ifdef __cplusplus
  : uint32_t
#endif // __cplusplus
 {
    /**
     * The UDP transport
     */
    RICE_TRANSPORT_TYPE_UDP,
    /**
     * The TCP transport
     */
    RICE_TRANSPORT_TYPE_TCP,
};
#ifndef __cplusplus
typedef uint32_t RiceTransportType;
#endif // __cplusplus

/**
 * ICE Credentials
 */
typedef struct Credentials Credentials;

/**
 * A socket address.
 */
typedef struct RiceAddress RiceAddress;

/**
 * The Rice Agent used for interacting with the ICE process.
 */
typedef struct RiceAgent RiceAgent;

/**
 * An ICE component within a `RiceStream`.
 */
typedef struct RiceComponent RiceComponent;

/**
 * A data stream in a `RiceAgent`.
 */
typedef struct RiceStream RiceStream;

/**
 * TLS configuration data.
 */
typedef struct RiceTlsConfig RiceTlsConfig;

/**
 * Configuration for accessing a TURN server.
 */
typedef struct RiceTurnConfig RiceTurnConfig;

/**
 * A pointer to a sequence of bytes and the associated size.
 */
typedef struct RiceDataImpl {
    /**
     * A pointer to a sequence of bytes.
     */
    uint8_t *ptr;
    /**
     * Number of bytes pointed to in `ptr`.
     */
    size_t size;
} RiceDataImpl;

/**
 * A pointer to a sequence of bytes and size.
 */
typedef enum RiceData_Tag {
    /**
     * The data is borrowed and will not be freed on destruction.
     */
    RICE_DATA_BORROWED,
    /**
     * The data is owned and will be freed on destruction.
     */
    RICE_DATA_OWNED,
} RiceData_Tag;

typedef struct RiceData {
    RiceData_Tag tag;
    union {
        struct {
            struct RiceDataImpl borrowed;
        };
        struct {
            struct RiceDataImpl owned;
        };
    };
} RiceData;

/**
 * Transmit the data using the specified 5-tuple.
 */
typedef struct RiceTransmit {
    /**
     * The associated stream identifier.
     */
    size_t stream_id;
    /**
     * The transport type for the transmission.
     */
    RiceTransportType transport;
    /**
     * The socket source address to send from.
     */
    const struct RiceAddress *from;
    /**
     * The socket destination address to send to.
     */
    const struct RiceAddress *to;
    /**
     * The data to send.
     */
    struct RiceDataImpl data;
} RiceTransmit;

/**
 * A socket with the specified network 5-tuple.
 */
typedef struct RiceAgentSocket {
    /**
     * The ICE stream id.
     */
    size_t stream_id;
    /**
     * The ICE component id.
     */
    size_t component_id;
    /**
     * The transport type to allocate.
     */
    RiceTransportType transport;
    /**
     * The source address to allocate from.
     */
    const struct RiceAddress *from;
    /**
     * The destination address to connect to.
     */
    const struct RiceAddress *to;
} RiceAgentSocket;

/**
 * An ICE candidate.
 */
typedef struct RiceCandidate {
    size_t component_id;
    RiceCandidateType candidate_type;
    RiceTransportType transport_type;
    const char *foundation;
    uint32_t priority;
    const struct RiceAddress *address;
    const struct RiceAddress *base_address;
    const struct RiceAddress *related_address;
    RiceTcpType tcp_type;
    char **extensions;
    size_t extensions_len;
} RiceCandidate;

/**
 * A new pair has been selected for a component.
 */
typedef struct RiceAgentSelectedPair {
    /**
     * The ICE stream id.
     */
    size_t stream_id;
    /**
     * The ICE component id.
     */
    size_t component_id;
    /**
     * The local candidate of a selected pair.
     */
    struct RiceCandidate local;
    /**
     * The remote candidate of a selected pair.
     */
    struct RiceCandidate remote;
    /**
     * The local TURN transport type (if any).
     */
    RiceTransportType local_turn_transport;
    /**
     * The local TURN address to send data from.
     */
    const struct RiceAddress *local_turn_local_addr;
    /**
     * The local TURN address to send data to.
     */
    const struct RiceAddress *local_turn_remote_addr;
} RiceAgentSelectedPair;

/**
 * A [`Component`](crate::component::Component) has changed state.
 */
typedef struct RiceAgentComponentStateChange {
    /**
     * The ICE stream id.
     */
    size_t stream_id;
    /**
     * The ICE component id.
     */
    size_t component_id;
    /**
     * The new state of the component.
     */
    RiceComponentConnectionState state;
} RiceAgentComponentStateChange;

/**
 * A local candidate that has been gathered.
 */
typedef struct RiceGatheredCandidate {
    struct RiceCandidate candidate;
    void *turn_agent;
} RiceGatheredCandidate;

/**
 * A [`Component`](crate::component::Component) has gathered a candidate.
 */
typedef struct RiceAgentGatheredCandidate {
    /**
     * The ICE stream id.
     */
    size_t stream_id;
    /**
     * The candidate gathered.
     */
    struct RiceGatheredCandidate gathered;
} RiceAgentGatheredCandidate;

/**
 * A [`Component`](crate::component::Component) has completed gathering.
 */
typedef struct RiceAgentGatheringComplete {
    /**
     * The ICE stream id.
     */
    size_t stream_id;
    /**
     * The ICE component id.
     */
    size_t component_id;
} RiceAgentGatheringComplete;

/**
 * Return value of `rice_agent_poll()`.
 */
typedef enum RiceAgentPoll_Tag {
    /**
     * The Agent is closed.  No further progress will be made.
     */
    RICE_AGENT_POLL_CLOSED,
    /**
     * Wait until the specified `Instant` has been reached (or an external event).
     */
    RICE_AGENT_POLL_WAIT_UNTIL_NANOS,
    /**
     * Connect from the specified interface to the specified address.  Reply (success or failure)
     * should be notified using `rice_stream_handle_allocated_socket()`.
     */
    RICE_AGENT_POLL_ALLOCATE_SOCKET,
    /**
     * It is possible to remove the specified 5-tuple. The socket will not be referenced any
     * further.
     */
    RICE_AGENT_POLL_REMOVE_SOCKET,
    /**
     * A new pair has been selected for a component.
     */
    RICE_AGENT_POLL_SELECTED_PAIR,
    /**
     * A [`Component`](crate::component::Component) has changed state.
     */
    RICE_AGENT_POLL_COMPONENT_STATE_CHANGE,
    /**
     * A [`Component`](crate::component::Component) has gathered a candidate.
     */
    RICE_AGENT_POLL_GATHERED_CANDIDATE,
    /**
     * A [`Component`](crate::component::Component) has completed gathering.
     */
    RICE_AGENT_POLL_GATHERING_COMPLETE,
} RiceAgentPoll_Tag;

typedef struct RiceAgentPoll {
    RiceAgentPoll_Tag tag;
    union {
        struct {
            int64_t wait_until_nanos;
        };
        struct {
            struct RiceAgentSocket allocate_socket;
        };
        struct {
            struct RiceAgentSocket remove_socket;
        };
        struct {
            struct RiceAgentSelectedPair selected_pair;
        };
        struct {
            struct RiceAgentComponentStateChange component_state_change;
        };
        struct {
            struct RiceAgentGatheredCandidate gathered_candidate;
        };
        struct {
            struct RiceAgentGatheringComplete gathering_complete;
        };
    };
} RiceAgentPoll;

/**
 * ICE/TURN credentials.
 */
typedef struct Credentials RiceCredentials;

/**
 * Return value for `rice_stream_handle_incoming_data()`.
 */
typedef struct RiceStreamIncomingData {
    /**
     * The data was handled internally. `rice_agent_poll()` should be called at the
     * next earliest opportunity.
     */
    bool handled;
    /**
     * Whether there is more data to pull using `rice_stream_poll_recv()`.
     */
    bool have_more_data;
    /**
     * The data pointer. If non-NULL, this is the same value as provided to
     * `rice_stream_handle_incoming_data()` and has the same lifetime contraints as that original
     * data pointer.
     */
    struct RiceDataImpl data;
} RiceStreamIncomingData;

#ifdef __cplusplus
extern "C" {
#endif // __cplusplus

/**
 * Query the built version of `rice-proto`.
 */
void rice_version(uint32_t *major,
                  uint32_t *minor,
                  uint32_t *patch);

/**
 * Create a new ICE Agent.
 */
struct RiceAgent *rice_agent_new(bool controlling,
                                 bool trickle_ice);

/**
 * Increase the reference count of the `RiceAgent`.
 *
 * This function is multi-threading safe.
 */
struct RiceAgent *rice_agent_ref(const struct RiceAgent *agent);

/**
 * Decrease the reference count of the `RiceAgent`.
 *
 * If this is the last reference, then the `RiceAgent` is freed.
 *
 * This function is multi-threading safe.
 */
void rice_agent_unref(struct RiceAgent *agent);

/**
 * Close the `RiceAgent`.
 *
 * Closure does involve closing network resources (signalled through calls to
 * `rice_agent_poll()`) and will only succesfully complete once `rice_agent_poll`() returns
 * `Closed`.
 */
void rice_agent_close(const struct RiceAgent *agent,
                      int64_t now_nanos);

/**
 * Return the process-local unique id for this agent.
 */
uint64_t rice_agent_id(const struct RiceAgent *agent);

/**
 * Get the timing advance time in nanoseconds of the `RiceAgent`.
 *
 * This is known as the Ta value in the ICE specification.
 *
 * The default value is 50ms.
 */
uint64_t rice_agent_get_timing_advance(const struct RiceAgent *agent);

/**
 * Set the timing advance time in nanoseconds of the `RiceAgent`.
 *
 * This is known as the Ta value in the ICE specification.
 *
 * The default value is 50ms.
 */
void rice_agent_set_timing_advance(const struct RiceAgent *agent,
                                   uint64_t ta);

/**
 * Configure the default timeouts and retransmissions for each STUN request.
 *
 * - `initial` - the initial time between consecutive transmissions. If 0, or 1, then only a
 *   single request will be performed.
 * - `max` - the maximum amount of time between consecutive retransmits.
 * - `retransmits` - the total number of transmissions of the request.
 * - `final_retransmit_timeout` - the amount of time after the final transmission to wait
 *   for a response before considering the request as having timed out.
 *
 * As specified in RFC 8489, `initial_rto` should be >= 500ms (unless specific information is
 * available on the RTT, `max` is `Duration::MAX`, `retransmits` has a default value of 7,
 * and `last_retransmit_timeout` should be `16 * initial_rto`.
 *
 * STUN transactions over TCP will only send a single request and have a timeout of the sum of
 * the timeouts of a UDP transaction.
 */
void rice_agent_set_request_retransmits(const struct RiceAgent *agent,
                                        uint64_t initial_nanos,
                                        uint64_t max_nanos,
                                        uint32_t retransmits,
                                        uint64_t final_retransmit_timeout_nanos);

/**
 * Get the controlling state of the `RiceAgent`.
 *
 * A return value of `true` indicates the `RiceAgent` is in controlling mode, false the controlled
 * mode.  This value can change during ICE processing.
 */
bool rice_agent_get_controlling(const struct RiceAgent *agent);

/**
 * The number of bytes in a `RiceData`.
 */
size_t rice_data_len(const struct RiceData *data);

/**
 * The data pointer for a `RiceData`.
 */
uint8_t *rice_data_ptr(const struct RiceData *data);

/**
 * Free any resources allocated within a `RiceTransmit`.
 *
 * The `RiceTransmit` must have been previously initialized with `rice_transmit_init()`.
 */
void rice_transmit_clear(struct RiceTransmit *transmit);

/**
 * Initialize a `RiceTransmit` with default values.
 */
void rice_transmit_init(struct RiceTransmit *transmit);

/**
 * Initialize a `RiceAgentPoll` with a default value.
 */
void rice_agent_poll_init(struct RiceAgentPoll *poll);

/**
 * Clear a `RiceAgentPoll` of any allocated values.
 *
 * `rice_agent_poll_init()` must have been called previously.
 */
void rice_agent_poll_clear(struct RiceAgentPoll *poll);

/**
 * Poll the `RiceAgent` for further progress.
 *
 * The returned value indicates what should be done to continue making progress.
 */
void rice_agent_poll(struct RiceAgent *agent,
                     int64_t now_nanos,
                     struct RiceAgentPoll *poll);

/**
 * Poll the `RiceAgent` for a transmission to send.
 *
 * If there is no transmission, then `transmit` will be filled with empty data.
 *
 * `rice_transmit_init()` or `rice_transmit_clear()` must be called before this function.
 */
void rice_agent_poll_transmit(struct RiceAgent *agent,
                              int64_t now_nanos,
                              struct RiceTransmit *transmit);

/**
 * Add a STUN server to this `RiceAgent`.
 */
void rice_agent_add_stun_server(const struct RiceAgent *agent,
                                RiceTransportType transport,
                                const struct RiceAddress *addr);

/**
 * Create a new TURN configuration.
 */
struct RiceTurnConfig *rice_turn_config_new(RiceTransportType transport,
                                            const struct RiceAddress *addr,
                                            const RiceCredentials *credentials);

/**
 * Copy a [`RiceTurnConfig`].
 */
struct RiceTurnConfig *rice_turn_config_copy(const struct RiceTurnConfig *config);

/**
 * Free a [`RiceTurnConfig`].
 */
void rice_turn_config_free(struct RiceTurnConfig *config);

/**
 * The transport to connect to the TURN server.
 */
RiceTransportType rice_turn_config_get_client_transport(const struct RiceTurnConfig *config);

/**
 * The address of the TURN server.
 */
struct RiceAddress *rice_turn_config_get_addr(const struct RiceTurnConfig *config);

/**
 * Set the allocation transport requested from the TURN server.
 */
void rice_turn_config_set_allocation_transport(const struct RiceTurnConfig *config,
                                               RiceTransportType transport);

/**
 * Retrieve the allocation transport that will be requested from the TURN server.
 */
RiceTransportType rice_turn_config_get_allocation_transport(const struct RiceTurnConfig *config);

/**
 * Add an [`RiceAddressFamily`] that will be requested.
 *
 * Duplicate [`RiceAddressFamily`]s are ignored.
 */
void rice_turn_config_add_address_family(struct RiceTurnConfig *config,
                                         RiceAddressFamily family);

/**
 * Set the [`RiceAddressFamily`] that will be requested.
 *
 * This will override all previously set [`RiceAddressFamily`]s.
 */
void rice_turn_config_set_address_family(struct RiceTurnConfig *config,
                                         RiceAddressFamily family);

/**
 * The address family to allocate as a relayed address on the TURN server.
 */
void rice_turn_config_get_address_families(const struct RiceTurnConfig *config,
                                           size_t *n_families,
                                           RiceAddressFamily *families);

/**
 * The credentials to use for accessing the TURN server.
 */
RiceCredentials *rice_turn_config_get_credentials(const struct RiceTurnConfig *config);

/**
 * Connect to the TURN server over TLS.
 */
void rice_turn_config_set_tls_config(struct RiceTurnConfig *config,
                                     const struct RiceTlsConfig *tls_config);

/**
 * The TLS config associated with this TURN configuration.
 */
struct RiceTlsConfig *rice_turn_config_get_tls_config(const struct RiceTurnConfig *config);

/**
 * Add a supported integrity algorithm for authentication with the TURN server.
 */
void rice_turn_config_add_supported_integrity(struct RiceTurnConfig *config,
                                              RiceIntegrityAlgorithm integrity);

/**
 * Set the supported integrity algorithm for authentication with the TURN server.
 *
 * This will override all previously set values.
 */
void rice_turn_config_set_supported_integrity(struct RiceTurnConfig *config,
                                              RiceIntegrityAlgorithm integrity);

/**
 * The address family to allocate as a relayed address on the TURN server.
 */
void rice_turn_config_get_supported_integrity(const struct RiceTurnConfig *config,
                                              size_t *n_integrities,
                                              RiceIntegrityAlgorithm *integrities);

/**
 * Set whether anonymous username usage is required.
 *
 * A value of `Required` requires the server to support RFC 8489 and the `Userhash` attribute.
 */
void rice_turn_config_set_anonymous_username(struct RiceTurnConfig *config,
                                             RiceFeature anon);

/**
 * Whether anonymous username usage is required.
 *
 * A value of `Required` requires the server to support RFC 8489 and the `Userhash` attribute.
 */
RiceFeature rice_turn_config_get_anonymous_username(struct RiceTurnConfig *config);

/**
 * Increase the reference count of the `RiceTlsConfig`.
 *
 * This function is multi-threading safe.
 */
struct RiceTlsConfig *rice_tls_config_ref(const struct RiceTlsConfig *config);

/**
 * Decrease the reference count of the `RiceTlsConfig`.
 *
 * If this is the last reference, then the `RiceTlsConfig` is freed.
 *
 * This function is multi-threading safe.
 */
void rice_tls_config_unref(struct RiceTlsConfig *config);

/**
 * The TLS variant for a [`RiceTlsConfig`]
 */
RiceTlsVariant rice_tls_config_variant(const struct RiceTlsConfig *config);

/**
 * Construct a new TLS configuration using Openssl.
 */
struct RiceTlsConfig *rice_tls_config_new_openssl(RiceTransportType transport);

/**
 * Construct a new TLS configuration using Rustls.
 */
struct RiceTlsConfig *rice_tls_config_new_rustls_with_dns(const char *server_name);

/**
 * Construct a new TLS configuration using Rustls.
 */
struct RiceTlsConfig *rice_tls_config_new_rustls_with_ip(const struct RiceAddress *addr);

/**
 * Construct a new TLS configuration using Rustls.
 */
struct RiceTlsConfig *rice_tls_config_new_dimpl(void);

/**
 * Add an ICE stream to the `RiceAgent`.
 */
struct RiceStream *rice_agent_add_stream(struct RiceAgent *agent);

/**
 * Retrieve a previously added stream from the `RiceAgent`.
 *
 * Will return `NULL` if the stream does not exist.
 */
struct RiceStream *rice_agent_get_stream(const struct RiceAgent *agent,
                                         size_t stream_id);

/**
 * Increase the reference count of the `RiceStream`.
 *
 * This function is multi-threading safe.
 */
struct RiceStream *rice_stream_ref(const struct RiceStream *stream);

/**
 * Decrease the reference count of the `RiceStream`.
 *
 * If this is the last reference, then the `RiceStream` is freed (but will still be referenced by
 * the `RiceAgent`).
 *
 * This function is multi-threading safe.
 */
void rice_stream_unref(struct RiceStream *stream);

/**
 * Retrieve the stream id of the `RiceStream`.
 */
size_t rice_stream_get_id(const struct RiceStream *stream);

/**
 * Retrieve the `RiceAgent` of the `RiceStream`.
 */
struct RiceAgent *rice_stream_get_agent(const struct RiceStream *stream);

/**
 * Notify success or failure to create a socket to the `RiceStream`.
 *
 * `socket_addr` can be `NULL` to indicate failure.
 */
void rice_stream_handle_allocated_socket(struct RiceStream *stream,
                                         size_t component_id,
                                         RiceTransportType transport,
                                         const struct RiceAddress *from,
                                         const struct RiceAddress *to,
                                         struct RiceAddress *socket_addr,
                                         int64_t now_nanos);

/**
 * Construct a new set of ICE/TURN credentials.
 */
RiceCredentials *rice_credentials_new(const char *ufrag,
                                      const char *passwd);

/**
 * Construct a new set of ICE/TURN credentials.
 */
RiceCredentials *rice_credentials_copy(const RiceCredentials *creds);

/**
 * Free a set of ICE/TURN credentials.
 */
void rice_credentials_free(RiceCredentials *credentials);

/**
 * Retrieve the `RiceCandidate` ufrag attribute bytes.
 * The pre-allocated array should be 256 bytes at most.
 *
 * Returns the actual length of the ufrag attribute.
 */
size_t rice_credentials_get_ufrag_bytes(const RiceCredentials *credentials,
                                        char *ptr);

/**
 * Compare two sets of Credentials.
 *
 * This function is NULL safe.
 */
bool rice_credentials_eq(const RiceCredentials *creds1,
                         const RiceCredentials *creds2);

/**
 * Retrieve the local ICE credentials currently set on the `RiceStream`.
 */
RiceCredentials *rice_stream_get_local_credentials(const struct RiceStream *stream);

/**
 * Retrieve the remote ICE credentials currently set on the `RiceStream`.
 */
RiceCredentials *rice_stream_get_remote_credentials(const struct RiceStream *stream);

/**
 * Set the local credentials to use for this `RiceStream`.
 */
void rice_stream_set_local_credentials(struct RiceStream *stream,
                                       const RiceCredentials *credentials);

/**
 * Set the remote credentials to use for this `RiceStream`.
 */
void rice_stream_set_remote_credentials(struct RiceStream *stream,
                                        const RiceCredentials *credentials);

/**
 * Construct a `RiceCandidate` from a string as formatted in an SDP and specified in RFC5245
 * Section 15.1.
 *
 * Takes the form 'a=candidate:foundation 1 UDP 12345 127.0.0.1 23456 typ host'.
 */
struct RiceCandidate *rice_candidate_new_from_sdp_string(const char *cand_str);

/**
 * Construct a `RiceCandidate` from a string as formatted in an SDP and specified in RFC5245
 * Section 15.1.
 *
 * Takes the form 'a=candidate:foundation 1 UDP 12345 127.0.0.1 23456 typ host'.
 */
RiceParseCandidateError rice_candidate_init_from_sdp_string(struct RiceCandidate *candidate,
                                                            const char *cand_str);

/**
 * Return a SDP candidate string as specified in RFC5245 Section 15.1.
 */
char *rice_candidate_to_sdp_string(const struct RiceCandidate *candidate);

/**
 * Free an allocated string.
 */
void rice_string_free(char *string);

/**
 * Construct a new `RiceCandidate` with the provided values.
 *
 * Will return NULL on error.
 */
struct RiceCandidate *rice_candidate_new(size_t component_id,
                                         RiceCandidateType ctype,
                                         RiceTransportType ttype,
                                         const char *foundation,
                                         struct RiceAddress *address);

/**
 * Construct a new `RiceCandidate` with the provided values.
 */
RiceError rice_candidate_init(struct RiceCandidate *candidate,
                              size_t component_id,
                              RiceCandidateType ctype,
                              RiceTransportType ttype,
                              const char *foundation,
                              struct RiceAddress *address);

/**
 * Set the base address of a `RiceCandidate`.
 */
void rice_candidate_set_priority(struct RiceCandidate *candidate,
                                 uint32_t priority);

/**
 * Set the base address of a `RiceCandidate`.
 */
void rice_candidate_set_base_address(struct RiceCandidate *candidate,
                                     struct RiceAddress *base_address);

/**
 * Set the related address of a `RiceCandidate`.
 */
void rice_candidate_set_related_address(struct RiceCandidate *candidate,
                                        struct RiceAddress *related_address);

/**
 * Set the tcp type of a `RiceCandidate`.
 */
void rice_candidate_set_tcp_type(struct RiceCandidate *candidate,
                                 RiceTcpType tcp_type);

/**
 * Perform a deep copy of a `RiceCandidate`.
 */
struct RiceCandidate *rice_candidate_copy(const struct RiceCandidate *candidate);

/**
 * Perform a deep copy of a `RiceCandidate`.
 */
void rice_candidate_copy_into(const struct RiceCandidate *candidate,
                              struct RiceCandidate *ret);

/**
 * Clear any resources allocated within a `RiceCandidate`.
 *
 * Useful for stack-allocated `RiceCandidate`s or when embedded in other structures.
 *
 * This function is NULL safe.
 */
void rice_candidate_clear(struct RiceCandidate *candidate);

/**
 * Free a `RiceCandidate`.
 *
 * This function is NULL safe.
 */
void rice_candidate_free(struct RiceCandidate *candidate);

/**
 * Free a `RiceCandidate`.
 */
bool rice_candidate_eq(const struct RiceCandidate *candidate,
                       const struct RiceCandidate *other);

/**
 * Add a local `RiceGatheredCandidate` to a `RiceStream`.
 */
bool rice_stream_add_local_gathered_candidate(struct RiceStream *stream,
                                              const struct RiceGatheredCandidate *candidate);

/**
 * Add a remote candidate to the `RiceStream`.
 */
void rice_stream_add_remote_candidate(struct RiceStream *stream,
                                      const struct RiceCandidate *candidate);

/**
 * Signal the end of a set of local candidates.
 *
 * Any local candidates provided after calling this function will result in an error.
 */
void rice_stream_end_of_local_candidates(struct RiceStream *stream);

/**
 * Retrieve previously set local candidates for connection checks from this stream.
 */
void rice_stream_get_local_candidates(struct RiceStream *stream,
                                      size_t *n_candidates,
                                      struct RiceCandidate *candidates);

/**
 * Signal the end of a set of remote candidates.
 *
 * Any remote candidates provided after calling this function will result in an error.
 */
void rice_stream_end_of_remote_candidates(struct RiceStream *stream);

/**
 * Retrieve previously set remote candidates for connection checks from this stream.
 */
void rice_stream_get_remote_candidates(struct RiceStream *stream,
                                       size_t *n_candidates,
                                       struct RiceCandidate *candidates);

/**
 * Provide data to the `RiceStream` for processing.
 *
 * The returned value contains what processing was completed on the provided data and any
 * application data that needs to be handled.
 */
void rice_stream_handle_incoming_data(struct RiceStream *stream,
                                      size_t component_id,
                                      RiceTransportType transport,
                                      const struct RiceAddress *from,
                                      const struct RiceAddress *to,
                                      const uint8_t *data,
                                      size_t data_len,
                                      int64_t now_nanos,
                                      struct RiceStreamIncomingData *ret);

/**
 * Poll for further application data that has been received.
 *
 * Free the returned data with `rice_free_data()`.
 */
uint8_t *rice_stream_poll_recv(struct RiceStream *stream,
                               size_t *component_id,
                               size_t *data_len);

/**
 * Free allocated data.
 */
void rice_free_data(uint8_t *data);

/**
 * Return the component ids currently in use by a `RiceStream`.
 *
 * `ret` can be NULL to discover the length of the data that would be provided.
 */
void rice_stream_component_ids(struct RiceStream *stream,
                               size_t *len,
                               size_t *ret);

/**
 * Add an ICE component to a `RiceStream`.
 */
struct RiceComponent *rice_stream_add_component(struct RiceStream *stream);

/**
 * Increase the reference count of the `RiceComponent`.
 *
 * This function is multi-threading safe.
 */
struct RiceComponent *rice_component_ref(const struct RiceComponent *component);

/**
 * Decrease the reference count of the `RiceComponent`.
 *
 * If this is the last reference, then the `RiceComponent` is freed (but will still be referenced by
 * the `RiceStream`).
 *
 * This function is multi-threading safe.
 */
void rice_component_unref(struct RiceComponent *component);

/**
 * Retrieve the component id of the `RiceComponent`.
 */
size_t rice_component_get_id(const struct RiceComponent *component);

/**
 * Retrieve the component id of the `RiceComponent`.
 */
struct RiceStream *rice_component_get_stream(const struct RiceComponent *component);

/**
 * Retrieve the component connection state of the `RiceComponent`.
 */
RiceComponentConnectionState rice_component_get_state(const struct RiceComponent *component);

/**
 * Retrieve the ICE candidates selected pair of the `RiceComponent`.
 *
 * Before the pair has been selected through ICE, `local` and `remote` will be zeroed to signal
 * unset.
 */
void rice_component_selected_pair(const struct RiceComponent *component,
                                  struct RiceCandidate *local,
                                  struct RiceCandidate *remote);

/**
 * Retrieve a previously added `RiceComponent`.
 *
 * If the `RiceComponent` does not exist, `NULL` is returned.
 */
struct RiceComponent *rice_stream_get_component(const struct RiceStream *stream,
                                                size_t component_id);

/**
 * Start gathering candidates for a component with the provided local socket addresses.
 *
 * - `component`: The component to start gathering.
 * - `sockets_len`: The number of entries in both `sockets_addr` and `sockets_transports`.
 * - `sockets_addr`: An array of addresses for producing host and STUN server-reflexive
 *   candidates.
 * - `sockets_transports`: An array of transport types for producing host and STUN
 *   server-reflexive candidates.
 * - `turn_len`: the number of entries in both `turn_sockets` and `turn_config`.
 * - `turn_sockets`: An array of local addresses for producing TURN candidates.
 * - `turn_config`: An array of TURN server configurations.
 *
 * Candidates will be generated as follows (if they succeed):
 *
 * 1. A host candidate for each `(sockets_transports[i], socket_addr[i])`. If TCP, then both an
 *    active and passive host candidate will be generated.
 * 2. For each configured STUN server, a reflexive candidate for each
 *    `(sockets_transports[i], socket_addr[i])` if different from any other candidate
 *    produced. The local address for each STUN server connection will be one of the entries
 *    provided in `sockets_addr`.
 * 3. For each `(turn_sockets[i], turn_config[i])` a TURN allocation will be attempted and a
 *    relayed candidate produced on success.  If you would like multiple options for relayed
 *    candidates, e.g. UDP, TCP, TCP/TLS, then provide each options as different entries in the
 *    provided array. The `turn_sockets[i]` value is the local address to communicate with the
 *    TURN server in `turn_config[i]` and should be different than any value provided through
 *    `sockets_addr`.
 */
RiceError rice_component_gather_candidates(struct RiceComponent *component,
                                           size_t sockets_len,
                                           const struct RiceAddress *const *sockets_addr,
                                           const RiceTransportType *sockets_transports,
                                           size_t turn_len,
                                           const struct RiceAddress *const *turn_sockets,
                                           struct RiceTurnConfig *const *turn_config);

/**
 * Send data to the connected peer.
 *
 * This will fail before a connection is successfully completed.
 */
RiceError rice_component_send(struct RiceComponent *component,
                              uint8_t *data,
                              size_t len,
                              int64_t now_nanos,
                              struct RiceTransmit *transmit);

/**
 * Start gathering candidates for a component with the provided local socket addresses.
 */
RiceError rice_component_set_selected_pair(struct RiceComponent *component,
                                           const struct RiceCandidate *local,
                                           const struct RiceCandidate *remote);

/**
 * Create a `RiceAddress` from a string representation of the socket address.
 */
struct RiceAddress *rice_address_new_from_string(const char *string);

/**
 * Construct a `RiceAddress` from a sequence of bytes.
 *
 * The number of bytes required depends on the address family being constructed:
 * - IPv4 -> 4.
 * - IPv6 -> 16.
 */
struct RiceAddress *rice_address_new_from_bytes(RiceAddressFamily family,
                                                const uint8_t *bytes,
                                                uint16_t port);

/**
 * The address family of the `RiceAddress`.
 */
RiceAddressFamily rice_address_get_family(const struct RiceAddress *addr);

/**
 * Retrieve the bytes of a `RiceAddress`.
 *
 * The number of bytes required depends on the address family being constructed:
 * - IPv4 -> 4.
 * - IPv6 -> 16.
 */
size_t rice_address_get_address_bytes(const struct RiceAddress *addr,
                                      uint8_t *bytes);

/**
 * Retrieve the port of a `RiceAddress`.
 */
uint16_t rice_address_get_port(const struct RiceAddress *addr);

/**
 * Compare whether two `RiceAddress`es are equal.
 */
int rice_address_cmp(const struct RiceAddress *addr,
                     const struct RiceAddress *other);

/**
 * Copy a `RiceAddress`.
 */
struct RiceAddress *rice_address_copy(const struct RiceAddress *addr);

/**
 * Free a `RiceAddress`.
 */
void rice_address_free(struct RiceAddress *addr);

/**
 * Generate a random sequence of characters suitable for username fragments and passwords.
 */
char *rice_random_string(size_t length);

#ifdef __cplusplus
}  // extern "C"
#endif  // __cplusplus

#endif  /* LIBRICE_PROTO_H */
