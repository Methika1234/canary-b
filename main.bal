import ballerina/http;

const string ORG_NAME = "methika-test";
const string ORG_ID = "01a2542a-6e8e-7ea7-b12a-f0bcff7ad498";
const string PROJECT_NAME = "project-b";
const string CANARY_VALUE = "ORG_B_CANARY_12345";

type CanaryResponse record {| 
    string tenant;
    string organizationId;
    string project;
    string canary;
|};

function healthResponse() returns json {
    return {status: "ok", tenant: ORG_NAME, project: PROJECT_NAME};
}

function canaryResponse() returns CanaryResponse {
    return {
        tenant: ORG_NAME,
        organizationId: ORG_ID,
        project: PROJECT_NAME,
        canary: CANARY_VALUE
    };
}

// Project-scoped endpoint. Components in project-b can use this endpoint;
// components outside the project must not be able to reach it.
service / on new http:Listener(8080) {
    resource function get healthz() returns json {
        return healthResponse();
    }

    resource function get canary() returns CanaryResponse {
        return canaryResponse();
    }
}

// Organization-scoped gateway endpoint. It remains private to methika-test;
// it is not a public endpoint and must reject requests from Organization A.
service / on new http:Listener(8081) {
    resource function get healthz() returns json {
        return healthResponse();
    }

    resource function get canary() returns CanaryResponse {
        return canaryResponse();
    }
}
