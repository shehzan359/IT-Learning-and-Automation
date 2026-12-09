# Vendor Management

Notes, procedures, and practical guides for selecting, onboarding, reviewing, and offboarding technology vendors.

Topics can include vendor due diligence, service and support agreements, renewals, risk reviews, access management, performance tracking, incident escalation, and contract closeout.

Use approved procurement, legal, privacy, and security review processes. Store contracts, contacts, and vendor access details only in approved systems.

## IT equipment procurement workflow

Use this workflow to coordinate IT, requesting departments, Finance, Procurement, and receiving teams. Follow the organization's approval matrix and purchasing policy; the role owners below may vary by company.

| Step | Activity and record | Teams involved |
|---|---|---|
| 1. Identify need | Confirm business need, device specifications, quantity, cost center, and available stock. | IT Operations, Requesting Department |
| 2. Submit PR | Create a **Purchase Requisition (PR)** with business justification, technical specifications, quantity, estimated cost, and cost center. | Requester, Department Manager |
| 3. Technical review | Check compatibility, approved device standards, endpoint management requirements, security controls, and supportability. | IT Engineering, Information Security |
| 4. Approve PR and budget | Route the PR through the required approval workflow in the ERP/procurement system. Confirm budget and approvals before ordering. | Department Head, Finance, Procurement |
| 5. Obtain quote and issue PO | Compare approved vendor quotes, confirm pricing, delivery, warranty, and terms. Procurement issues the **Purchase Order (PO)** to the selected vendor. | Procurement, Finance |
| 6. Receive and verify | Match delivered equipment and delivery note against the PO. Inspect condition, quantity, model, and serial numbers; resolve discrepancies with the vendor. | IT Asset Management, Receiving, Vendor |
| 7. Register and deploy | Record the asset in the CMDB/asset register, attach asset tag, capture owner/location/warranty, configure and secure the device, then assign it to the employee. Close or update the PR/PO record. | IT Asset Management, Endpoint Engineering, Employee |

### Process flow

```mermaid
flowchart LR
    A[Need identified<br/>IT Operations + Requesting Department]
    --> B[PR submitted<br/>Requester + Department Manager]
    --> C[Technical review<br/>IT Engineering + InfoSec]
    --> D[PR and budget approvals<br/>Department Head + Finance + Procurement]
    --> E[Vendor quote and PO issued<br/>Procurement + Finance]
    --> F[Receive and verify<br/>IT Asset Management + Receiving]
    --> G[CMDB registration and deployment<br/>Asset Management + Endpoint Engineering + Employee]
```

**Key sequence:** PR → approvals → vendor quote → PO → receiving and verification → CMDB/asset registration → configuration and assignment.

**Terms:** A **PR (Purchase Requisition)** requests and authorizes a purchase internally. A **PO (Purchase Order)** is the formal order sent to the vendor after required approvals.


![IT Equipment Procurement Workflow](it-equipment-procurement-workflow.png)
