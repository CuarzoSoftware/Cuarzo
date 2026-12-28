// SPDX-License-Identifier: MIT OR Apache-2.0

#ifndef LIBRICE_IO_H
#define LIBRICE_IO_H


#define RICE_IO_MAJOR 0
#define RICE_IO_MINOR 4
#define RICE_IO_PATCH 3


#include <stdarg.h>
#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>
#include <stdlib.h>
#include "rice-proto.h"

/**
 * A cancellation object for a particular task.
 */
typedef struct RiceIoCancel RiceIoCancel;

/**
 * A collection of sockets that can be waited on concurrently.
 */
typedef struct RiceSockets RiceSockets;

/**
 * Listener for incoming TCP connections.
 */
typedef struct RiceTcpListener RiceTcpListener;

/**
 * A connected TCP socket.
 */
typedef struct RiceTcpSocket RiceTcpSocket;

/**
 * A UDP socket.
 */
typedef struct RiceUdpSocket RiceUdpSocket;

/**
 * A callback function when a TCP connection has been made.
 *
 * `stream` can be `NULL` if the connection was unsuccessful.
 */
typedef void (*RiceIoOnTcpConnect)(struct RiceTcpSocket*,
                                   void *data);

/**
 * Callback for when an incoming TCP connection is received.
 */
typedef void (*RiceIoOnTcpListen)(struct RiceTcpSocket*,
                                  void *data);

/**
 * Callback when the associated user data should be freed.
 */
typedef void (*RiceIoDestroy)(void *data);

/**
 * Callback notification that data is available for reading
 */
typedef void (*RiceIoNotify)(void *data);

/**
 * A received sequence of bytes from a particular resource.
 */
typedef struct RiceIoData {
    RiceTransportType transport;
    RiceAddress *from;
    RiceAddress *to;
    size_t len;
} RiceIoData;

/**
 * A socket has been closed.
 */
typedef struct RiceIoClosed {
    RiceTransportType transport;
    RiceAddress *from;
    RiceAddress *to;
} RiceIoClosed;

/**
 * Return value options when attempting to receive data from a remote resource.
 */
typedef enum RiceIoRecv_Tag {
    RICE_IO_RECV_WOULD_BLOCK,
    RICE_IO_RECV_DATA,
    RICE_IO_RECV_CLOSED,
} RiceIoRecv_Tag;

typedef struct RiceIoRecv {
    RiceIoRecv_Tag tag;
    union {
        struct {
            struct RiceIoData data;
        };
        struct {
            struct RiceIoClosed closed;
        };
    };
} RiceIoRecv;

#ifdef __cplusplus
extern "C" {
#endif // __cplusplus

/**
 * Construct a UDP socket with the specified local address.
 */
struct RiceUdpSocket *rice_udp_socket_new(const RiceAddress *local_addr);

/**
 * Increase the reference count of the `RiceUdpSocket`.
 *
 * This function is multi-threading safe.
 */
struct RiceUdpSocket *rice_udp_socket_ref(struct RiceUdpSocket *udp);

/**
 * Decrease the reference count of the `RiceUdpSocket`.
 *
 * If this is the last reference, then the `RiceUdpSocket` is freed.
 *
 * This function is multi-threading safe.
 */
void rice_udp_socket_unref(struct RiceUdpSocket *udp);

/**
 * Retreive the local bound address of the `RiceUdpSocket`.
 */
RiceAddress *rice_udp_socket_local_addr(const struct RiceUdpSocket *udp);

/**
 * Retrieve the local address of a connected TCP socket.
 */
RiceAddress *rice_tcp_socket_local_addr(struct RiceTcpSocket *tcp);

/**
 * Retrieve the remote address of a connected TCP socket.
 */
RiceAddress *rice_tcp_socket_remote_addr(struct RiceTcpSocket *tcp);

/**
 * Construct a new cancellation object.
 */
struct RiceIoCancel *rice_io_cancel_new(void);

/**
 * Free a `RiceIoCancel`.
 */
void rice_io_cancel_free(struct RiceIoCancel *cancel);

/**
 * Cancel a task referenced by a `RiceIoCancel`.
 */
void rice_io_cancel_cancel(struct RiceIoCancel *cancel);

/**
 * Connect over TCP to a remote address.
 */
void rice_tcp_connect(const RiceAddress *remote_addr,
                      RiceIoOnTcpConnect on_connect,
                      void *data,
                      struct RiceIoCancel *cancel);

/**
 * Listen for TCP connections on the provided local address.
 *
 * `NULL` is returned on failure.
 */
struct RiceTcpListener *rice_tcp_listen(const RiceAddress *local_addr,
                                        RiceIoOnTcpListen on_listen,
                                        void *data,
                                        RiceIoDestroy destroy);

/**
 * Increase the reference count of the `RiceTcpListener`.
 *
 * This function is multi-threading safe.
 */
struct RiceTcpListener *rice_tcp_listener_ref(struct RiceTcpListener *listener);

/**
 * Decrease the reference count of the `RiceTcpListener`.
 *
 * If this is the last reference, then the `RiceListener` is freed.
 *
 * This function is multi-threading safe.
 */
void rice_tcp_listener_unref(struct RiceTcpListener *listener);

/**
 * Retrieve the local address of the `RiceTcpListener`.
 */
RiceAddress *rice_tcp_listener_local_addr(struct RiceTcpListener *listener);

/**
 * Construct a new `RiceSockets` object with the specified notification functions.
 */
struct RiceSockets *rice_sockets_new_with_notify(RiceIoNotify io_notify,
                                                 void *io_data,
                                                 RiceIoDestroy io_destroy);

/**
 * Construct a new `RiceSockets` object.
 */
struct RiceSockets *rice_sockets_new(void);

/**
 * Increase the reference count of the `RiceSocket`.
 *
 * This function is multi-threading safe.
 */
struct RiceSockets *rice_sockets_ref(struct RiceSockets *sockets);

/**
 * Decrease the reference count of the `RiceSockets`.
 *
 * If this is the last reference, then the `RiceSockets` is freed.
 *
 * This function is multi-threading safe.
 */
void rice_sockets_unref(struct RiceSockets *sockets);

/**
 * Set the notification callbacks for this `RiceSockets`.
 *
 * This function is multi-threading safe.
 */
void rice_sockets_set_notify(struct RiceSockets *sockets,
                             RiceIoNotify io_notify,
                             void *io_data,
                             RiceIoDestroy io_destroy);

/**
 * Set the Type-Of-Service (TOS) field on the `RiceSockets`.
 *
 * This function is multi-threading safe.
 */
void rice_sockets_set_tos(const struct RiceSockets *sockets,
                          int32_t tos);

/**
 * Set the send and receive buffer sizes, expressed in bytes, on the
 * `RiceSockets`.
 *
 * This function is multi-threading safe.
 */
void rice_sockets_set_buffer_sizes(const struct RiceSockets *sockets,
                                   uint32_t send_buffer_size,
                                   uint32_t recv_buffer_size);

/**
 * Set the TCP and UDP read and write timeouts, expressed in micro-seconds, on
 * the `RiceSockets`.
 *
 * This function is multi-threading safe.
 */
RiceError rice_sockets_set_timeouts(const struct RiceSockets *sockets,
                                    uint64_t read_timeout,
                                    uint64_t write_timeout);

/**
 * Add a `RiceUdpSocket` to this `RiceSockets`.
 *
 * This will cause the UDP socket to produce notifications when it is readable and has data.
 */
bool rice_sockets_add_udp(struct RiceSockets *sockets,
                          struct RiceUdpSocket *udp);

/**
 * Add a `RiceTcpSocket` to this `RiceSockets.
 *
 * This will cause the TCP socket to produce notifications when it is readable and has data.
 */
bool rice_sockets_add_tcp(struct RiceSockets *sockets,
                          struct RiceTcpSocket *tcp);

/**
 * Remove a TCP socket from this `RiceSockets.
 */
struct RiceTcpSocket *rice_sockets_remove_tcp(struct RiceSockets *sockets,
                                              const RiceAddress *local_addr,
                                              const RiceAddress *remote_addr);

/**
 * Remove a UDP socket from this `RiceSockets.
 */
struct RiceUdpSocket *rice_sockets_remove_udp(struct RiceSockets *sockets,
                                              const RiceAddress *local_addr);

/**
 * Retrieve a list of local addresses interfaces.
 */
RiceAddress **rice_interfaces(size_t *ret_len);

/**
 * Free a list of `RiceAddresses` retrieved from `rice_interfaces()`.
 */
void rice_addresses_free(RiceAddress **addresses,
                         size_t len);

/**
 * Send data using the specified network 5-tuple.
 *
 * If the relevant socket has not been added to this `RiceSockets`, an error will be returned.
 */
RiceError rice_sockets_send(struct RiceSockets *sockets,
                            RiceTransportType transport,
                            const RiceAddress *from,
                            const RiceAddress *to,
                            const uint8_t *data,
                            size_t len);

/**
 * Clear any allocated resources from the `RiceIoRecv`.
 */
void rice_recv_clear(struct RiceIoRecv *recv);

/**
 * Attempt to receive data into a provided data pointer.
 */
void rice_sockets_recv(struct RiceSockets *sockets,
                       uint8_t *data,
                       size_t len,
                       struct RiceIoRecv *ret);

#ifdef __cplusplus
}  // extern "C"
#endif  // __cplusplus

#endif  /* LIBRICE_IO_H */
