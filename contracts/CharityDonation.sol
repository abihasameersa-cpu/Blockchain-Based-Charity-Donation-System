

pragma solidity ^0.8.20;

contract CharityDonation {

    address public owner;

    struct Campaign {
        uint256 id;
        string name;
        uint256 goalAmount;
        uint256 totalRaised;
        uint256 totalDistributed;
        bool exists;
    }

    mapping(uint256 => Campaign) public campaigns;

    event CampaignCreated(uint256 campaignId, string name);
    event DonationReceived(
        uint256 campaignId,
        address donor,
        uint256 amount
    );
    event FundsDistributed(
        uint256 campaignId,
        address recipient,
        uint256 amount
    );

    modifier onlyOwner() {
        require(msg.sender == owner, "Only owner can perform this action");
        _;
    }

    constructor() {
        owner = msg.sender;
    }

    function createCampaign(
        uint256 _id,
        string memory _name,
        uint256 _goalAmount
    ) public onlyOwner {
        require(!campaigns[_id].exists, "Campaign already exists");
        require(_goalAmount > 0, "Goal must be greater than zero");

        campaigns[_id] = Campaign({
            id: _id,
            name: _name,
            goalAmount: _goalAmount,
            totalRaised: 0,
            totalDistributed: 0,
            exists: true
        });

        emit CampaignCreated(_id, _name);
    }

    function donate(uint256 _campaignId) public payable {
        require(campaigns[_campaignId].exists, "Campaign does not exist");
        require(msg.value > 0, "Donation must be greater than zero");

        campaigns[_campaignId].totalRaised += msg.value;

        emit DonationReceived(_campaignId, msg.sender, msg.value);
    }

    function distributeFunds(
        uint256 _campaignId,
        address payable _recipient,
        uint256 _amount
    ) public onlyOwner {
        require(campaigns[_campaignId].exists, "Campaign does not exist");
        require(_recipient != address(0), "Invalid recipient");
        require(_amount > 0, "Amount must be greater than zero");
        require(
            _amount <= campaigns[_campaignId].totalRaised -
            campaigns[_campaignId].totalDistributed,
            "Insufficient available funds"
        );

        campaigns[_campaignId].totalDistributed += _amount;

        (bool success, ) = _recipient.call{value: _amount}("");
        require(success, "Transfer failed");

        emit FundsDistributed(_campaignId, _recipient, _amount);
    }

    function getCampaign(uint256 _campaignId)
        public
        view
        returns (Campaign memory)
    {
        require(campaigns[_campaignId].exists, "Campaign does not exist");
        return campaigns[_campaignId];
    }
}
