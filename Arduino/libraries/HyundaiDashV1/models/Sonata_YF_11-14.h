// 2011-2014 Hyundai Sonata (YF), US-built VIN: 5NPEB, P/N: 94001-3Q014

#include <HyundaiDashV1.h>

const uint8_t calibEctValues[12] = {0, 143, 148, 153, 158, 212, 214, 216, 219, 222, 225, 230};

HyundaiDashV1 cluster(
    // HS1Role, HS2Role
    HyundaiDashV1::HighSideRole::TSG, HyundaiDashV1::HighSideRole::TSG,
    // LS1Role, LS2Role
    HyundaiDashV1::LowSideRole::OIL, HyundaiDashV1::LowSideRole::CEL,
    // C_CANLightID, tailLightID, tailLightIndex0, tailLightIndex0Value, tailLightIndex1, tailLightIndex1Value
    0x0, 0x104, 2, 8, 0, 0,
    // highBeamID, highBeamIndex, highBeamValue
    0x100, 4, 2,
    // fogLightID, fogLightIndex, fogLightValue
    0x100, 4, 1,
    // fuseSwID, fuseSwIndex, fuseSwValue
    0x0, 0, 0,
    // extraDataID, extraDataIndex, extraDataValue
    0x0, 0, 0,
    // turnSignalID, turnSignalIndex, turnSignalLeftValue, turnSignalRightValue
    0x0, 0, 0, 0,
    // calibEctValues - calibrated ECT values
    calibEctValues,
    //hasBodyCAN, enableTurnSignalSound, maxSpeed, needleSweep
    true, true, 260, false
);