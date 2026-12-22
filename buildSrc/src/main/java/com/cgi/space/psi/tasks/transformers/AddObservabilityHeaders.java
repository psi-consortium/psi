/*
 * Copyright 2026 CGI Deutschland B.V. & Co. KG
 *
 * The copyright of this file is vested in CGI Deutschland B.V. & Co. KG.
 * Licensed under the CGI Space Germany License, Version 1.1 (the "License"); you may not use this file except in compliance with the License.
 *
 * If a copy of this license was not distributed with this file, please contact CGI Deutschland B.V. & Co. KG.
 *
 * This file may only be reproduced in whole or in part, or stored in a retrieval system, or transmitted in any form,
 * or by any means electronic, mechanical, photocopying or otherwise, either with the prior permission of CGI Deutschland B.V. & Co. KG
 * or in accordance with the terms of a contract made with CGI Deutschland B.V. & Co. KG on use of this source code.
 */
package com.cgi.space.psi.tasks.transformers;

import io.swagger.v3.oas.models.Components;
import io.swagger.v3.oas.models.OpenAPI;
import io.swagger.v3.oas.models.Operation;
import io.swagger.v3.oas.models.PathItem;
import io.swagger.v3.oas.models.headers.Header;
import io.swagger.v3.oas.models.media.StringSchema;
import io.swagger.v3.oas.models.parameters.Parameter;
import io.swagger.v3.oas.models.responses.ApiResponse;
import java.util.LinkedHashMap;
import lombok.ToString;

/**
 * Declares the headers of the chapter "Observability" of the PSI-ICD: {@code traceparent} and
 * {@code X-Correlation-ID} on every request, and {@code X-Correlation-ID} on every response.
 * <p>
 * The headers are optional and carry no pattern, because a server must not refuse a request for them:
 * it starts a new trace, or sets a new correlation identifier, when a header is missing or not valid.
 */
@ToString
public class AddObservabilityHeaders implements OasTransformer {

    static final String CORRELATION_ID = "X-Correlation-ID";
    static final String TRACEPARENT = "traceparent";

    private static final String CORRELATION_ID_REQUEST_DESCRIPTION =
            "Correlation identifier of the processing. See PSI-ICD, chapter Observability.";
    private static final String CORRELATION_ID_RESPONSE_DESCRIPTION =
            "Correlation identifier of the request. See PSI-ICD, chapter Observability.";
    private static final String TRACEPARENT_DESCRIPTION =
            "W3C Trace Context. See PSI-ICD, chapter Observability.";

    @Override
    public void accept(OpenAPI api) {
        addComponents(api);
        if (api.getPaths() != null) {
            for (PathItem path : api.getPaths().values()) {
                for (Operation operation : path.readOperations()) {
                    addRequestParameters(operation);
                    if (operation.getResponses() != null) {
                        operation.getResponses().values().forEach(AddObservabilityHeaders::addResponseHeader);
                    }
                }
            }
        }
        if (api.getComponents().getResponses() != null) {
            api.getComponents().getResponses().values().forEach(AddObservabilityHeaders::addResponseHeader);
        }
    }

    private static void addComponents(OpenAPI api) {
        if (api.getComponents() == null) {
            api.setComponents(new Components());
        }
        Components components = api.getComponents();
        components.addParameters(CORRELATION_ID, new Parameter()
                .in("header")
                .name(CORRELATION_ID)
                .required(false)
                .description(CORRELATION_ID_REQUEST_DESCRIPTION)
                .schema(new StringSchema()));
        components.addParameters(TRACEPARENT, new Parameter()
                .in("header")
                .name(TRACEPARENT)
                .required(false)
                .description(TRACEPARENT_DESCRIPTION)
                .schema(new StringSchema()));
        components.addHeaders(CORRELATION_ID, new Header()
                .description(CORRELATION_ID_RESPONSE_DESCRIPTION)
                .schema(new StringSchema()));
    }

    private static void addRequestParameters(Operation operation) {
        for (String name : new String[] { CORRELATION_ID, TRACEPARENT }) {
            String ref = "#/components/parameters/" + name;
            boolean present = operation.getParameters() != null
                    && operation.getParameters().stream().anyMatch(p -> ref.equals(p.get$ref()));
            if (!present) {
                operation.addParametersItem(new Parameter().$ref(ref));
            }
        }
    }

    /**
     * Adds the header to an inline response; a reference to a response of the components is skipped,
     * the referenced response gets the header itself.
     */
    private static void addResponseHeader(ApiResponse response) {
        if (response.get$ref() != null) {
            return;
        }
        if (response.getHeaders() == null) {
            response.setHeaders(new LinkedHashMap<>());
        }
        response.getHeaders().putIfAbsent(CORRELATION_ID, new Header().$ref("#/components/headers/" + CORRELATION_ID));
    }

}
